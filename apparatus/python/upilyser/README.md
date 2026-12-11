# UPI Transaction Log Analyser

A small, single-page Django project for a student demonstration. The page has four actions: **Generate CSV**, **Download CSV**, **Analyse**, and **Clear**. There are no charts, JavaScript libraries, database models, login screens, upload workflows or additional dashboard pages.

## Requirements

- Python 3.10 or later
- Django 5.2

## Run the project

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

Install Django and start the server:

```bash
pip install -r requirements.txt
python manage.py runserver
```

Open **http://127.0.0.1:8000/**.

## How to use

1. Click **Generate CSV**. The application creates `data/transactions.csv` with 500 synthetic transactions.
2. Click **Download CSV** to save the generated file.
3. Click **Analyse** to display all requested reports and suspicious transactions on the same page.
4. Click **Clear** to remove the generated CSV and `logs/errors.log`, returning the page to its initial state.

## Analysis included

- Daily transaction totals, including successful and failed amounts.
- Top five receivers by successful transaction amount.
- Successful and failed transaction counts and percentages.
- Busiest hour of the day.
- Amount anomaly detection using sender mean, standard deviation, `math.sqrt()` and a z-score greater than 3.
- Rapid transaction detection for more than five transactions from one sender in a rolling ten-minute period, using `datetime`.
- First-time receiver detection for transactions of ₹10,000 or more.
- Risk points of 40, 35 and 25 for the three rules, with flagged transactions ranked by a hand-written insertion sort. No `sort()` or `sorted()` is used.
- Invalid CSV rows are skipped and recorded in `logs/errors.log`. File handles in the generator and parser are closed in `finally` blocks.

## Project structure

```text
upilyser/
├── manage.py
├── requirements.txt
├── README.md
├── upilyser/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── analyser/
│   ├── apps.py
│   ├── urls.py
│   ├── views.py
│   ├── generator.py
│   └── analysis.py
├── templates/analyser/home.html
├── static/analyser/style.css
├── data/
└── logs/
```

The application uses synthetic data only. It is an academic rule-based demonstration, not a live UPI integration or production fraud detection system.
