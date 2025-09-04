IF NOT EXISTS (SELECT name FROM master.dbo.sysdatabases WHERE name = 'edtech_analytics')
BEGIN
    CREATE DATABASE edtech_analytics;
END
GO

USE edtech_analytics;
GO

CREATE TABLE students (
    student_id INT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    course VARCHAR(50),
    enrollment_date DATE,
    last_login DATE,
    days_since_last_login INT,
    login_count_7d INT,
    login_count_30d INT,
    video_watch_minutes INT,
    assignments_completed INT,
    engagement_level VARCHAR(10),
    quiz_1 INT,
    quiz_2 INT,
    quiz_3 INT,
    quiz_4 INT,
    quiz_5 INT,
    average_quiz_score DECIMAL(5,2),
    dropout_risk VARCHAR(10),
    intervention_needed BIT
);
GO

CREATE TABLE student_activity_log (
    log_id INT IDENTITY(1,1) PRIMARY KEY,
    student_id INT,
    activity_date DATE,
    activity_type VARCHAR(50),
    duration_minutes INT,
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);
GO