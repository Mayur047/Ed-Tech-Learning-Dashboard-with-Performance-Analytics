import sqlite3
import pandas as pd
from config import DB_CONFIG

class EdTechDB:
    def __init__(self):
        self.connection = sqlite3.connect(':memory:')
        self._create_tables()

    def _create_tables(self):
        self.connection.execute('''
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT,
            course TEXT,
            enrollment_date TEXT,
            last_login TEXT,
            days_since_last_login INTEGER,
            login_count_7d INTEGER,
            login_count_30d INTEGER,
            video_watch_minutes INTEGER,
            assignments_completed INTEGER,
            engagement_level TEXT,
            quiz_1 INTEGER,
            quiz_2 INTEGER,
            quiz_3 INTEGER,
            quiz_4 INTEGER,
            quiz_5 INTEGER,
            average_quiz_score REAL,
            dropout_risk TEXT,
            intervention_needed INTEGER
        )
        ''')

        self.connection.execute('''
        CREATE TABLE IF NOT EXISTS student_activity_log (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            activity_date TEXT,
            activity_type TEXT,
            duration_minutes INTEGER,
            FOREIGN KEY (student_id) REFERENCES students(student_id)
        )
        ''')

    def import_from_csv(self, csv_path):
        df = pd.read_csv(csv_path)
        df.to_sql('students', self.connection, if_exists='replace', index=False)

    def get_students(self):
        return pd.read_sql('SELECT * FROM students', self.connection)

    def get_engagement_metrics(self):
        return pd.read_sql('''
            SELECT
                course,
                AVG(login_count_7d) as avg_weekly_logins,
                AVG(video_watch_minutes) as avg_watch_time,
                AVG(average_quiz_score) as avg_score,
                COUNT(CASE WHEN dropout_risk IN ('Medium', 'High') THEN 1 END) as at_risk_count
            FROM students
            GROUP BY course
        ''', self.connection)

    def close(self):
        self.connection.close()