# EdTech Learning Dashboard with Performance Analytics

This project provides a comprehensive dashboard for tracking student engagement, quiz performance, and identifying at-risk students in an Ed-Tech environment.

## Features

- **Student Engagement Tracking**: Monitor login frequency, video watch time, and assignment completion
- **Performance Analytics**: Visualize quiz scores and track progress over time
- **Dropout Risk Identification**: Flag students who may need intervention
- **Multi-platform Integration**: Streamlit web app + Power BI dashboard

## Technologies Used

- **Streamlit**: Interactive web dashboard
- **Pandas**: Data processing and analysis
- **SQL**: Data storage and querying
- **Power BI**: Advanced visualizations (see powerbi/ folder)

## Setup Instructions

1. Install requirements:
    pip install -r requirements.txt

2. Run the Streamlit app:
    streamlit run app.py

3. For Power BI:
- Open `powerbi/edtech_analytics.pbix` in Power BI Desktop
- Connect to your data source (CSV or SQL database)

## Data Sources

The dashboard works with:
- Sample CSV data (`data/student_data.csv`)
- SQL database (schema in `data/database.sql`)

## Customization

Edit `config.py` to:
- Change database connection settings
- Adjust risk thresholds
- Modify dashboard parameters