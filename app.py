import streamlit as st
import pandas as pd
import plotly.express as px
from scripts.data_processing import preprocess_student_data, calculate_engagement_trends, identify_at_risk_students
from scripts.database import EdTechDB
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="EdTech Learning Dashboard",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    db = EdTechDB()
    db.import_from_csv('data/student_data.csv')
    df = db.get_students()
    df = preprocess_student_data(df)
    engagement_trends = calculate_engagement_trends(df)
    at_risk = identify_at_risk_students(df)
    db.close()
    return df, engagement_trends, at_risk

df, engagement_trends, at_risk = load_data()


st.sidebar.title("Filters")
selected_course = st.sidebar.selectbox(
    "Select Course",
    options=['All'] + list(df['course'].unique())
)

selected_engagement = st.sidebar.multiselect(
    "Engagement Level",
    options=df['engagement_level'].unique(),
    default=df['engagement_level'].unique()
)

if selected_course != 'All':
    df_filtered = df[df['course'] == selected_course]
    at_risk_filtered = at_risk[at_risk['course'] == selected_course]
else:
    df_filtered = df
    at_risk_filtered = at_risk

df_filtered = df_filtered[df_filtered['engagement_level'].isin(selected_engagement)]

st.title("EdTech Learning Analytics Dashboard")
st.markdown("""
    Track student engagement, quiz performance, and identify at-risk students.
""")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Students", len(df_filtered))
col2.metric("Avg Quiz Score", f"{df_filtered['average_quiz_score'].mean():.1f}")
col3.metric("Avg Engagement", df_filtered['engagement_level'].mode()[0])
col4.metric("At-Risk Students", len(at_risk_filtered))

tab1, tab2, tab3 = st.tabs(["Overview", "Performance Analytics", "At-Risk Students"])

with tab1:
    st.subheader("Course Overview")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.pie(
            df_filtered,
            names='course',
            title='Course Distribution'
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.histogram(
            df_filtered,
            x='engagement_level',
            color='course',
            title='Engagement Level by Course'
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Engagement Trends (Last 30 Days)")
    fig = px.line(
        engagement_trends,
        x='date',
        y=['avg_logins', 'avg_watch_time'],
        title='Average Daily Logins and Watch Time',
        labels={'value': 'Metric', 'variable': 'Metric Type'}
    )
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Student Performance Analysis")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.box(
            df_filtered,
            y='average_quiz_score',
            x='course',
            color='engagement_level',
            title='Quiz Score Distribution by Course'
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.scatter(
            df_filtered,
            x='login_count_7d',
            y='average_quiz_score',
            color='course',
            size='video_watch_minutes',
            title='Performance vs Engagement'
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Quiz Progress Over Time")
    quiz_cols = ['quiz_1', 'quiz_2', 'quiz_3', 'quiz_4', 'quiz_5']
    quiz_avg = df_filtered[quiz_cols].mean()
    fig = px.line(
        x=range(1, 6),
        y=quiz_avg,
        title='Average Quiz Scores (1-5)',
        labels={'x': 'Quiz Number', 'y': 'Average Score'}
    )
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.subheader("At-Risk Students Analysis")

    if not at_risk_filtered.empty:
        st.dataframe(
            at_risk_filtered[
                ['name', 'course', 'engagement_level', 'average_quiz_score',
                 'days_since_last_login', 'dropout_risk']
            ].sort_values('dropout_risk', ascending=False),
            column_config={
                "name": "Student Name",
                "course": "Course",
                "engagement_level": "Engagement",
                "average_quiz_score": "Avg Score",
                "days_since_last_login": "Days Inactive",
                "dropout_risk": "Risk Level"
            },
            use_container_width=True
        )

        col1, col2 = st.columns(2)

        with col1:
            fig = px.pie(
                at_risk_filtered,
                names='dropout_risk',
                title='Risk Level Distribution'
            )
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig = px.histogram(
                at_risk_filtered,
                x='course',
                color='dropout_risk',
                title='At-Risk Students by Course'
            )
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.success("No at-risk students found with current filters!")

st.sidebar.markdown("---")
st.sidebar.info("""
**Power BI Integration**:
For advanced analytics and historical trends,
see the Power BI dashboard included in the project files.
""")