# Задача 3: Проста ML-інтеграція

## Технології

FastAPI, scikit-learn, joblib.

## Використання

1. Навчання моделі

Перш за все потрібно навчити модель розпізнавати текст. Для цього в корені проєкту необхідно щоб був файл `tasks.csv`.

Приклад наповнення файлу:

```csv
task_description,priority
"Fix login bug on website",high
"Update user profile page",low
"Implement new API endpoint",high
"Refactor old code",low
...
```

Якщо є файл з тренувальними даними `tasks.csv`, потрібно навчити модель. Для цього:

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app/train.py
```

Linux/MacOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 app/train.py   # Linux
```

Завдяки використанню бібліотеки `joblib` в корені проєкту створюється файл `tasks_model.joblib` з нашою вже натренованою моделлю.

2. Використання моделі

Для початку потрібно запустити FastAPI. Для цього:

```bash
uvicorn app.main:app --reload
```

Використання моделі відбувається через POST запит на API ендпоінт `/predict`.

Приклад запиту:

```bash
curl -X POST "http://localhost:8000/predict" -H "Content-Type: application/json" -d '{"task": "Fix login bug on website"}'
```

Відповідь буде у форматі JSON, наприклад:

```json
{
  "task": "Fix login bug on website",
  "priority": "high"
}
```
