import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

tasks_file_path = 'tasks.csv'
tasks_data = pd.read_csv(tasks_file_path)

X, y = tasks_data.task_description, tasks_data.priority

model_pipeline = Pipeline([
    ('tfidf', TfidfVectorizer()),
    ('clf', LogisticRegression())
])

model_pipeline.fit(X, y)
joblib.dump(model_pipeline, "tasks_model.joblib")