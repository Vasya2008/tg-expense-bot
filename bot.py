from decimal import Decimal
import telebot
from telebot import types

from app.config import ADMIN_IDS
from app.db import (
    add_expense,
    ensure_user,
    get_admin_stats,
    get_budget,
    get_spent_by_category,
    get_total_spent,
    is_admin,
    list_categories,
    reset_user_stats,
    set_budget,
)
from app.validators import parse_non_negative_decimal, parse_positive_decimal

BOT_TOKEN = "9071548798:AAFx85FLLsDfVoMd-QTUDQR5s48q1E6AeEc"

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN не задан")

bot = telebot.TeleBot(BOT_TOKEN)
user_states: dict[int, dict] = {}


def build_main_keyboard(show_admin: bool = False) -> types.ReplyKeyboardMarkup:
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row("Добавить трату", "Установить бюджет")
    kb.row("Статистика", "Категории")
    if show_admin:
        kb.row("Админ статистика")
    return kb


def build_categories_keyboard(categories: list[dict]) -> types.ReplyKeyboardMarkup:
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    for cat in categories:
        kb.row(f"{cat['id']}. {cat['name']}")
    kb.row("Отмена")
    return kb


def format_money(value: Decimal) -> str:
    return f"{value:.2f}"


def get_or_create_db_user(message: types.Message) -> int:
    user = message.from_user
    full_name = " ".join(filter(None, [user.first_name, user.last_name])).strip() or None
    return ensure_user(tg_id=user.id, username=user.username, full_name=full_name)


@bot.message_handler(commands=["start", "help"])
def handle_start(message: types.Message) -> None:
    user_states.pop(message.from_user.id, None)
    get_or_create_db_user(message)
    admin_flag = is_admin(message.from_user.id, ADMIN_IDS)
    text = (
        "Привет! Это бот для учёта личных расходов.\n\n"
        "Доступные действия:\n"
        "• Добавить трату — записать расход по категории\n"
        "• Установить бюджет — задать месячный лимит\n"
        "• Статистика — посмотреть расходы и остаток бюджета\n"
        "• Категории — список доступных категорий\n"
        "• /reset — обнулить статистику и бюджет"
    )
    bot.send_message(message.chat.id, text, reply_markup=build_main_keyboard(admin_flag))


@bot.message_handler(commands=["reset"])
def handle_reset_stats(message: types.Message) -> None:
    user_states.pop(message.from_user.id, None)
    db_user_id = get_or_create_db_user(message)
    admin_flag = is_admin(message.from_user.id, ADMIN_IDS)
    try:
        reset_user_stats(db_user_id)
        bot.send_message(
            message.chat.id,
            "Статистика обнулена: все расходы и бюджет удалены.",
            reply_markup=build_main_keyboard(admin_flag),
        )
    except Exception as e:
        bot.send_message(
            message.chat.id,
            f"Не удалось обнулить статистику: {e}",
            reply_markup=build_main_keyboard(admin_flag),
        )


@bot.message_handler(func=lambda m: m.text == "Отмена")
def handle_cancel(message: types.Message) -> None:
    user_states.pop(message.from_user.id, None)
    admin_flag = is_admin(message.from_user.id, ADMIN_IDS)
    bot.send_message(message.chat.id, "Действие отменено.", reply_markup=build_main_keyboard(admin_flag))


@bot.message_handler(func=lambda m: m.text == "Категории")
def handle_categories(message: types.Message) -> None:
    get_or_create_db_user(message)
    categories = list_categories()
    if not categories:
        bot.send_message(message.chat.id, "В базе пока нет категорий.")
        return
    lines = ["Доступные категории:"]
    for cat in categories:
        lines.append(f"{cat['id']}. {cat['name']}")
    bot.send_message(message.chat.id, "\n".join(lines))


@bot.message_handler(func=lambda m: m.text == "Установить бюджет")
def handle_budget_start(message: types.Message) -> None:
    db_user_id = get_or_create_db_user(message)
    user_states[message.from_user.id] = {
        "step": "await_budget",
        "db_user_id": db_user_id,
    }
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    kb.row("Отмена")
    bot.send_message(message.chat.id, "Введи сумму месячного бюджета (например, 50000):", reply_markup=kb)


@bot.message_handler(func=lambda m: m.text == "Добавить трату")
def handle_expense_start(message: types.Message) -> None:
    db_user_id = get_or_create_db_user(message)
    categories = list_categories()
    if not categories:
        bot.send_message(message.chat.id, "Сначала добавь категории в таблицу categories в БД.")
        return
    user_states[message.from_user.id] = {
        "step": "await_category",
        "db_user_id": db_user_id,
        "categories": {cat["id"]: cat["name"] for cat in categories},
    }
    bot.send_message(
        message.chat.id,
        "Выбери категорию из списка ниже:",
        reply_markup=build_categories_keyboard(categories),
    )


@bot.message_handler(func=lambda m: m.text == "Статистика")
def handle_stats(message: types.Message) -> None:
    db_user_id = get_or_create_db_user(message)
    total_spent = get_total_spent(db_user_id)
    budget = get_budget(db_user_id)
    by_cat = get_spent_by_category(db_user_id)

    lines = [f"Всего потрачено: {format_money(total_spent)}"]
    if budget is not None:
        remaining = budget - total_spent
        lines.append(f"Месячный бюджет: {format_money(budget)}")
        lines.append(f"Остаток бюджета: {format_money(remaining)}")
    else:
        lines.append("Месячный бюджет: не установлен")

    if by_cat:
        lines.append("\nПо категориям:")
        for row in by_cat:
            lines.append(f"• {row['category_name']}: {format_money(Decimal(str(row['total'])))}")

    bot.send_message(message.chat.id, "\n".join(lines))


@bot.message_handler(func=lambda m: m.text == "Админ статистика")
def handle_admin_stats(message: types.Message) -> None:
    get_or_create_db_user(message)
    if not is_admin(message.from_user.id, ADMIN_IDS):
        bot.send_message(message.chat.id, "У тебя нет прав администратора.")
        return
    stats = get_admin_stats()
    text = (
        "Общая статистика системы:\n"
        f"• Пользователей: {stats['users_count']}\n"
        f"• Всего записей о расходах: {stats['expenses_count']}\n"
        f"• Общая сумма расходов: {format_money(stats['total_amount'])}"
    )
    bot.send_message(message.chat.id, text)


@bot.message_handler(func=lambda m: m.from_user.id in user_states)
def handle_state_steps(message: types.Message) -> None:
    tg_id = message.from_user.id
    state = user_states.get(tg_id)
    if not state:
        return

    admin_flag = is_admin(tg_id, ADMIN_IDS)
    step = state.get("step")

    if step == "await_budget":
        amount = parse_non_negative_decimal(message.text)
        if amount is None:
            bot.send_message(message.chat.id, "Некорректная сумма. Введи положительное число или 0:")
            return
        set_budget(state["db_user_id"], amount)
        user_states.pop(tg_id, None)
        bot.send_message(
            message.chat.id,
            f"Бюджет обновлён: {format_money(amount)}",
            reply_markup=build_main_keyboard(admin_flag),
        )
        return

    if step == "await_category":
        raw = (message.text or "").strip()
        cat_id = None
        if "." in raw:
            prefix = raw.split(".", 1)[0].strip()
            if prefix.isdigit():
                cat_id = int(prefix)
        elif raw.isdigit():
            cat_id = int(raw)

        categories_map: dict[int, str] = state["categories"]
        if cat_id is None or cat_id not in categories_map:
            bot.send_message(message.chat.id, "Нажми на кнопку с категорией или введи её номер:")
            return

        state["category_id"] = cat_id
        state["category_name"] = categories_map[cat_id]
        state["step"] = "await_amount"
        kb = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        kb.row("Отмена")
        bot.send_message(
            message.chat.id,
            f"Категория: {state['category_name']}.\nВведи сумму расхода (например, 1500 или 450.50):",
            reply_markup=kb,
        )
        return

    if step == "await_amount":
        amount = parse_positive_decimal(message.text)
        if amount is None:
            bot.send_message(message.chat.id, "Сумма должна быть больше 0. Попробуй ещё раз:")
            return
        state["amount"] = amount
        state["step"] = "await_comment"
        kb = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        kb.row("Без комментария", "Отмена")
        bot.send_message(message.chat.id, "Добавь комментарий к трате или нажми «Без комментария»:", reply_markup=kb)
        return

    if step == "await_comment":
        raw_comment = (message.text or "").strip()
        comment = None if not raw_comment or raw_comment == "Без комментария" else raw_comment
        expense_id = add_expense(
            user_id=state["db_user_id"],
            category_id=state["category_id"],
            amount=state["amount"],
            comment=comment,
        )
        user_states.pop(tg_id, None)
        bot.send_message(
            message.chat.id,
            f"Трата #{expense_id} сохранена!\n"
            f"Категория: {state['category_name']}\n"
            f"Сумма: {format_money(state['amount'])}\n"
            f"Комментарий: {comment or '—'}",
            reply_markup=build_main_keyboard(admin_flag),
        )


@bot.message_handler(func=lambda m: True)
def handle_fallback(message: types.Message) -> None:
    admin_flag = is_admin(message.from_user.id, ADMIN_IDS)
    bot.send_message(
        message.chat.id,
        "Выбери действие с помощью кнопок ниже или нажми /start.",
        reply_markup=build_main_keyboard(admin_flag),
    )


if __name__ == "__main__":
    print("Бот запущен...")
    bot.infinity_polling(skip_pending=True)


if __name__ == "__main__":
    print("Бот запущен...")
    bot.infinity_polling(skip_pending=True)
