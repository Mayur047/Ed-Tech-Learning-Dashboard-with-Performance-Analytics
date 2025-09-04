import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def preprocess_student_data(df):
    date_cols = ['enrollment_date', 'last_login']
    for col in date_cols:
        df[col] = pd.to_datetime(df[col])

    df['days_enrolled'] = (datetime.now() - df['enrollment_date']).dt.days
    df['login_frequency'] = df['login_count_30d'] / 30
    df['completion_rate'] = df['assignments_completed'] / 10

    df['performance_category'] = pd.cut(
        df['average_quiz_score'],
        bins=[0, 60, 75, 90, 100],
        labels=['Low', 'Medium', 'High', 'Excellent']
    )

    return df

def calculate_engagement_trends(df, window=7):
    engagement_trends = {
        'date': pd.date_range(end=datetime.now(), periods=30).date,
        'avg_logins': np.random.randint(1, 10, size=30),
        'avg_watch_time': np.random.randint(10, 120, size=30)
    }
    return pd.DataFrame(engagement_trends)

def identify_at_risk_students(df, threshold=30):
    return df[
        (df['days_since_last_login'] > threshold) |
        (df['average_quiz_score'] < 60) |
        (df['dropout_risk'].isin(['Medium', 'High']))
    ].sort_values('dropout_risk', ascending=False)