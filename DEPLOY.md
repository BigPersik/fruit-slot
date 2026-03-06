# Деплой Fruit Slot (як попередній проєкт — 2 хости)

Як у koala-cluster: **бекенд (API) на Render**, **сайт (фронт) на Vercel**. Друзям скидаєш посилання на **Vercel**.

---

## 1. Код на GitHub

Якщо репо ще немає, у папці проєкту виконай:

```bash
cd "d:\Work\Test program\fruit-slot"
git init
git add .
git commit -m "Fruit Slot"
```

Створи **новий репозиторій** на GitHub (наприклад `fruit-slot`), потім:

```bash
git remote add origin https://github.com/Bigpersik/fruit-slot.git
git branch -M main
git push -u origin main
```

---

## 2. Бекенд (API) на Render.com

1. Зайди на [render.com](https://render.com) (безкоштовна реєстрація).
2. **New → Web Service**.
3. Підключи репозиторій з Fruit Slot (GitHub).
4. Налаштування:
   - **Name:** `fruit-slot` (або як хочеш).
   - **Region:** обери найближчий.
   - **Root Directory:** залиш порожнім (корінь репо).
   - **Runtime:** **Python 3**.
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn --bind 0.0.0.0:$PORT --workers 1 --threads 4 app:app`
5. Натисни **Create Web Service**.

Скопіюй посилання (наприклад `https://fruit-slot-xxxx.onrender.com`, **без слеша в кінці**) — воно потрібне для Vercel.

---

## 3. Фронт (сайт) на Vercel

1. [vercel.com](https://vercel.com) → **Add New** → **Project** → репо **fruit-slot**.
2. **Root Directory:** вкажи папку **`static`**.
3. **Environment Variables:** додай **`VITE_API_URL`** = посилання з Render (з кроку 2).
4. **Deploy**.

Після деплою з’явиться посилання типу `https://fruit-slot-xxx.vercel.app` — **його скидай друзям.**

---

## Якщо використовуєш render.yaml

У проєкті є файл **render.yaml**. У Render можна створити проєкт через **Blueprint**:  
**New → Blueprint** → підключи репо → Render сам підхопить один Web Service з `render.yaml`. Команди build/start братимуться звідти.

---

## Важливо

- На **безкоштовному** плані Render сервіс засинає після ~15 хв без запитів. Перший запит після цього може йти 30–60 с — це нормально.
- При наступних змінах у коді достатньо зробити **push** у `main` — Render сам перезбере і перезапустить сервіс.

---

## Перевірка

1. Відкрий посилання з Render (наприклад `https://fruit-slot-xxxx.onrender.com`).
2. Має з’явитися гра Fruit Slot, баланс, кнопки «Крутити» та «Поповнити баланс».
3. Якщо щось не відкривається — перевір у Render вкладку **Logs** (помилки збірки або запуску).

Готове посилання можна надсилати друзям.
