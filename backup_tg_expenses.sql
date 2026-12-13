--
-- PostgreSQL database dump
--

\restrict 3qNUKLrUB5awMyuy4H4OXEhjGj0jR2383vD23rRKybH2XeiQUhl2xbXqhyBnK3a

-- Dumped from database version 17.12
-- Dumped by pg_dump version 18.6

-- Started on 2026-12-11 01:23:05

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 224 (class 1259 OID 16439)
-- Name: budgets; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.budgets (
    id integer NOT NULL,
    user_id bigint,
    limit_amount numeric(12,2) NOT NULL,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT budgets_limit_amount_check CHECK ((limit_amount > (0)::numeric))
);
ALTER TABLE ONLY public.budgets ALTER COLUMN id SET (pg_attver=27892024);
ALTER TABLE ONLY public.budgets ALTER COLUMN user_id SET (pg_attver=27892024);
ALTER TABLE ONLY public.budgets ALTER COLUMN limit_amount SET (pg_attver=27892024);
ALTER TABLE ONLY public.budgets ALTER COLUMN updated_at SET (pg_attver=27892024);


ALTER TABLE public.budgets OWNER TO postgres;

--
-- TOC entry 223 (class 1259 OID 16438)
-- Name: budgets_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.budgets_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.budgets_id_seq OWNER TO postgres;

--
-- TOC entry 4841 (class 0 OID 0)
-- Dependencies: 223
-- Name: budgets_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.budgets_id_seq OWNED BY public.budgets.id;


--
-- TOC entry 220 (class 1259 OID 16402)
-- Name: categories; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.categories (
    id integer NOT NULL,
    user_id bigint,
    name text NOT NULL
);
ALTER TABLE ONLY public.categories ALTER COLUMN id SET (pg_attver=27719440);
ALTER TABLE ONLY public.categories ALTER COLUMN user_id SET (pg_attver=27719440);
ALTER TABLE ONLY public.categories ALTER COLUMN name SET (pg_attver=27719440);


ALTER TABLE public.categories OWNER TO postgres;

--
-- TOC entry 219 (class 1259 OID 16401)
-- Name: categories_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.categories_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.categories_id_seq OWNER TO postgres;

--
-- TOC entry 4842 (class 0 OID 0)
-- Dependencies: 219
-- Name: categories_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.categories_id_seq OWNED BY public.categories.id;


--
-- TOC entry 222 (class 1259 OID 16418)
-- Name: expenses; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.expenses (
    id integer NOT NULL,
    user_id bigint,
    category_id integer,
    amount numeric(12,2) NOT NULL,
    comment text,
    spent_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT expenses_amount_check CHECK ((amount > (0)::numeric))
);
ALTER TABLE ONLY public.expenses ALTER COLUMN id SET (pg_attver=27758552);
ALTER TABLE ONLY public.expenses ALTER COLUMN user_id SET (pg_attver=27758552);
ALTER TABLE ONLY public.expenses ALTER COLUMN category_id SET (pg_attver=27758552);
ALTER TABLE ONLY public.expenses ALTER COLUMN amount SET (pg_attver=27758552);
ALTER TABLE ONLY public.expenses ALTER COLUMN comment SET (pg_attver=27758552);
ALTER TABLE ONLY public.expenses ALTER COLUMN spent_at SET (pg_attver=27758552);


ALTER TABLE public.expenses OWNER TO postgres;

--
-- TOC entry 221 (class 1259 OID 16417)
-- Name: expenses_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.expenses_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.expenses_id_seq OWNER TO postgres;

--
-- TOC entry 4843 (class 0 OID 0)
-- Dependencies: 221
-- Name: expenses_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.expenses_id_seq OWNED BY public.expenses.id;


--
-- TOC entry 218 (class 1259 OID 16390)
-- Name: users; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.users (
    id integer NOT NULL,
    tg_id bigint NOT NULL,
    username text,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);
ALTER TABLE ONLY public.users ALTER COLUMN id SET (pg_attver=27613240);
ALTER TABLE ONLY public.users ALTER COLUMN tg_id SET (pg_attver=27613240);
ALTER TABLE ONLY public.users ALTER COLUMN username SET (pg_attver=27613240);
ALTER TABLE ONLY public.users ALTER COLUMN created_at SET (pg_attver=27613240);


ALTER TABLE public.users OWNER TO postgres;

--
-- TOC entry 217 (class 1259 OID 16389)
-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.users_id_seq OWNER TO postgres;

--
-- TOC entry 4844 (class 0 OID 0)
-- Dependencies: 217
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;


--
-- TOC entry 4661 (class 2604 OID 16442)
-- Name: budgets id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.budgets ALTER COLUMN id SET DEFAULT nextval('public.budgets_id_seq'::regclass);


--
-- TOC entry 4658 (class 2604 OID 16405)
-- Name: categories id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.categories ALTER COLUMN id SET DEFAULT nextval('public.categories_id_seq'::regclass);


--
-- TOC entry 4659 (class 2604 OID 16421)
-- Name: expenses id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.expenses ALTER COLUMN id SET DEFAULT nextval('public.expenses_id_seq'::regclass);


--
-- TOC entry 4656 (class 2604 OID 16393)
-- Name: users id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);


--
-- TOC entry 4835 (class 0 OID 16439)
-- Dependencies: 224
-- Data for Name: budgets; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.budgets (id, user_id, limit_amount, updated_at) FROM stdin;
1	100001	50000.00	2026-12-06 23:42:12.060758
\.


--
-- TOC entry 4831 (class 0 OID 16402)
-- Dependencies: 220
-- Data for Name: categories; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.categories (id, user_id, name) FROM stdin;
1	100001	Еда
2	100001	Транспорт
\.


--
-- TOC entry 4833 (class 0 OID 16418)
-- Dependencies: 222
-- Data for Name: expenses; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.expenses (id, user_id, category_id, amount, comment, spent_at) FROM stdin;
1	100001	1	1500.00	Обед	2026-12-06 23:42:12.060758
2	100001	2	600.00	Проезд	2026-12-06 23:42:12.060758
\.


--
-- TOC entry 4829 (class 0 OID 16390)
-- Dependencies: 218
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.users (id, tg_id, username, created_at) FROM stdin;
1	100001	test_user	2026-12-06 23:42:12.060758
\.


--
-- TOC entry 4845 (class 0 OID 0)
-- Dependencies: 223
-- Name: budgets_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.budgets_id_seq', 27, true);


--
-- TOC entry 4846 (class 0 OID 0)
-- Dependencies: 219
-- Name: categories_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.categories_id_seq', 54, true);


--
-- TOC entry 4847 (class 0 OID 0)
-- Dependencies: 221
-- Name: expenses_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.expenses_id_seq', 54, true);


--
-- TOC entry 4848 (class 0 OID 0)
-- Dependencies: 217
-- Name: users_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.users_id_seq', 27, true);


--
-- TOC entry 4676 (class 2606 OID 16446)
-- Name: budgets budgets_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.budgets
    ADD CONSTRAINT budgets_pkey PRIMARY KEY (id);


--
-- TOC entry 4678 (class 2606 OID 16448)
-- Name: budgets budgets_user_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.budgets
    ADD CONSTRAINT budgets_user_id_key UNIQUE (user_id);


--
-- TOC entry 4670 (class 2606 OID 16409)
-- Name: categories categories_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.categories
    ADD CONSTRAINT categories_pkey PRIMARY KEY (id);


--
-- TOC entry 4672 (class 2606 OID 16411)
-- Name: categories categories_user_id_name_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.categories
    ADD CONSTRAINT categories_user_id_name_key UNIQUE (user_id, name);


--
-- TOC entry 4674 (class 2606 OID 16427)
-- Name: expenses expenses_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.expenses
    ADD CONSTRAINT expenses_pkey PRIMARY KEY (id);


--
-- TOC entry 4666 (class 2606 OID 16398)
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- TOC entry 4668 (class 2606 OID 16400)
-- Name: users users_tg_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_tg_id_key UNIQUE (tg_id);


--
-- TOC entry 4682 (class 2606 OID 16449)
-- Name: budgets budgets_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.budgets
    ADD CONSTRAINT budgets_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(tg_id) ON DELETE CASCADE;


--
-- TOC entry 4679 (class 2606 OID 16412)
-- Name: categories categories_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.categories
    ADD CONSTRAINT categories_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(tg_id) ON DELETE CASCADE;


--
-- TOC entry 4680 (class 2606 OID 16433)
-- Name: expenses expenses_category_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.expenses
    ADD CONSTRAINT expenses_category_id_fkey FOREIGN KEY (category_id) REFERENCES public.categories(id) ON DELETE SET NULL;


--
-- TOC entry 4681 (class 2606 OID 16428)
-- Name: expenses expenses_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.expenses
    ADD CONSTRAINT expenses_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(tg_id) ON DELETE CASCADE;


-- Completed on 2026-12-11 01:23:06

--
-- PostgreSQL database dump complete
--

\unrestrict 3qNUKLrUB5awMyuy4H4OXEhjGj0jR2383vD23rRKybH2XeiQUhl2xbXqhyBnK3a

