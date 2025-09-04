import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime

fake = Faker()

def generate_student_data(num_students=200):
    courses = ['Data Science', 'Web Development', 'UX Design', 'Digital Marketing', 'Cybersecurity']
    data = []
    for _ in range(num_students):
        course = random.choice(courses)
        start_date = fake.date_between(start_date='-1y', end_date='today')
        last_login = fake.date_between(start_date=start_date, end_date='today')
        days_since_last_login = (datetime.now().date() - last_login).days
        
        if days_since_last_login > 30:
            engagement = 'Low'
        elif days_since_last_login > 7:
            engagement = 'Medium'
        else:
            engagement = 'High'
        
        if engagement == 'Low' and days_since_last_login > 60:
            dropout_risk = 'High'
        elif engagement == 'Low':
            dropout_risk = 'Medium'
        elif random.random() < 0.1:
            dropout_risk = 'Medium'
        else:
            dropout_risk = 'Low' if engagement == 'High' else 'None'
        
        quiz_scores = [min(100, max(0, int(np.random.normal(75, 15)))) for _ in range(5)]
        avg_score = sum(quiz_scores) / len(quiz_scores)
        
        data.append({
            'student_id': fake.unique.random_number(digits=5),
            'name': fake.name(),
            'email': fake.email(),
            'course': course,
            'enrollment_date': start_date,
            'last_login': last_login,
            'days_since_last_login': days_since_last_login,
            'login_count_7d': random.randint(0, 14),
            'login_count_30d': random.randint(0, 30),
            'video_watch_minutes': random.randint(0, 500),
            'assignments_completed': random.randint(0, 10),
            'engagement_level': engagement,
            'quiz_1': quiz_scores[0],
            'quiz_2': quiz_scores[1],
            'quiz_3': quiz_scores[2],
            'quiz_4': quiz_scores[3],
            'quiz_5': quiz_scores[4],
            'average_quiz_score': avg_score,
            'dropout_risk': dropout_risk,
            'intervention_needed': dropout_risk in ['Medium', 'High']
        })
    
    return pd.DataFrame(data)

student_df = generate_student_data()
student_df.to_csv("C:/Users/ankit/OneDrive/Desktop/edtech-dashboard/data/student_data.csv", index=False)