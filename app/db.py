from contextlib import contextmanager
from decimal import Decimal
import psycopg2
from psycopg2.extras import RealDictCursor

from app.config import DB_HOST, DB_NAME, DB_PASSWORD, DB_PORT, DB_USER


def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    )


@contextmanager
def db_cursor(commit: bool = False):
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            yield cur
        if commit:
            conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def ensure_user(tg_id: int, username: str | None = None, full_name: str | None = None) -> int:
    with db_cursor(commit=True) as cur:
        cur.execute(
            """
            INSERT INTO users (tg_id, username, full_name)
            VALUES (%s, %s, %s)
            ON CONFLICT (tg_id) DO UPDATE
            SET username = COALESCE(EXCLUDED.username, users.username),
                full_name = COALESCE(EXCLUDED.full_name, users.full_name)
            RETURNING tg_id
            """,
            (tg_id, username, full_name),
        )
        row = cur.fetchone()
        return int(row["tg_id"])


def is_admin(tg_id: int, config_admin_ids: set[int]) -> bool:
    if tg_id in config_admin_ids:
        return True
    with db_cursor() as cur:
        cur.execute(
            "SELECT is_admin FROM users WHERE tg_id = %s",
            (tg_id,),
        )
        row = cur.fetchone()
        return bool(row and row.get("is_admin"))


def list_categories() -> list[dict]:
    with db_cursor() as cur:
        cur.execute("SELECT id, name FROM categories ORDER BY id")
        return list(cur.fetchall())


def set_budget(user_id: int, amount: Decimal) -> None:
    with db_cursor(commit=True) as cur:
        cur.execute(
            """
            INSERT INTO budgets (user_id, limit_amount)
            VALUES (%s, %s)
            ON CONFLICT (user_id) DO UPDATE
            SET limit_amount = EXCLUDED.limit_amount,
                updated_at = CURRENT_TIMESTAMP
            """,
            (user_id, amount),
        )


def get_budget(user_id: int) -> Decimal | None:
    with db_cursor() as cur:
        cur.execute(
            "SELECT limit_amount FROM budgets WHERE user_id = %s",
            (user_id,),
        )
        row = cur.fetchone()
        if not row or row.get("limit_amount") is None:
            return None
        return Decimal(str(row["limit_amount"]))


def add_expense(user_id: int, category_id: int, amount: Decimal, comment: str | None = None) -> int:
    with db_cursor(commit=True) as cur:
        cur.execute(
            """
            INSERT INTO expenses (user_id, category_id, amount, comment)
            VALUES (%s, %s, %s, %s)
            RETURNING id
            """,
            (user_id, category_id, amount, comment),
        )
        row = cur.fetchone()
        return int(row["id"])


def get_total_spent(user_id: int) -> Decimal:
    with db_cursor() as cur:
        cur.execute(
            "SELECT COALESCE(SUM(amount), 0) AS total FROM expenses WHERE user_id = %s",
            (user_id,),
        )
        row = cur.fetchone()
        return Decimal(str(row["total"]))


def get_spent_by_category(user_id: int) -> list[dict]:
    with db_cursor() as cur:
        cur.execute(
            """
            SELECT c.name AS category_name, COALESCE(SUM(e.amount), 0) AS total
            FROM categories c
            LEFT JOIN expenses e
                ON e.category_id = c.id AND e.user_id = %s
            GROUP BY c.id, c.name
            ORDER BY c.id
            """,
            (user_id,),
        )
        return list(cur.fetchall())


def get_admin_stats() -> dict:
    with db_cursor() as cur:
        cur.execute("SELECT COUNT(*) AS cnt FROM users")
        users_cnt = int(cur.fetchone()["cnt"])
        cur.execute("SELECT COUNT(*) AS cnt FROM expenses")
        expenses_cnt = int(cur.fetchone()["cnt"])
        cur.execute("SELECT COALESCE(SUM(amount), 0) AS total FROM expenses")
        total_sum = Decimal(str(cur.fetchone()["total"]))
        return {
            "users_count": users_cnt,
            "expenses_count": expenses_cnt,
            "total_amount": total_sum,
        }


def reset_user_stats(user_id: int) -> None:
    with db_cursor(commit=True) as cur:
        cur.execute(
            "DELETE FROM expenses WHERE user_id = %s",
            (user_id,),
        )
        cur.execute(
            "DELETE FROM budgets WHERE user_id = %s",
            (user_id,),
        ),
            "total_amount": total_sum,
        }
