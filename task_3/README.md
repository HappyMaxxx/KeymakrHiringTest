# Task 3: Simple ML integration

## Technologies

FastAPI, scikit-learn, joblib.

## Usage

1. Training the model

First, you need to train the model to recognize text. To do this, you need to have a `tasks.csv` file in the root of the project.

Example of file contents:

```csv
task_description,priority
"Fix login bug on website",high
"Update user profile page",low
"Implement new API endpoint",high
"Refactor old code",low
...
```

If you have a training data file `tasks.csv`, you need to train the model. To do this:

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
python3 app/train.py
```

Thanks to the use of the `joblib` library, a file named `tasks_model.joblib` is created in the project root with our already trained model.

2. Using the model

First, you need to run FastAPI. To do this:

```bash
uvicorn app.main:app --reload
```

The model is used via a POST request to the API endpoint `/predict`.

Request example:

```bash
curl -X POST "http://localhost:8000/predict" -H "Content-Type: application/json" -d '{"task": "Fix login bug on website"}'
```

The response will be in JSON format, for example:

```json
{
  "task": "Fix login bug on website",
  "priority": "high"
}
```
