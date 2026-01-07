# AI-Ignite Health Dashboard 🏥

A comprehensive health monitoring dashboard for diabetes and hypertension patients, built with Streamlit.

## Features

### 📊 Interactive Visualizations

- **Blood Pressure Monitoring**: Track systolic and diastolic blood pressure trends with clinical thresholds
- **Blood Glucose Levels**: Monitor fasting and post-meal glucose with diabetes indicators
- **Heart Rate Tracking**: Continuous heart rate monitoring with normal range references
- **Health Score**: Combined health metric based on all vital signs
- **Sleep & Stress Analysis**: Track sleep duration and stress levels over time
- **Physical Activity**: Daily step counts with activity goals
- **Symptom Tracking**: Timeline and frequency analysis of reported symptoms

### 🎯 Key Capabilities

- Patient profile selection with demographic information
- Date range filtering for focused analysis
- Real-time metrics with delta indicators
- Clinical threshold reference lines
- Health recommendations based on current metrics
- Responsive design with multi-column layouts

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

2. Ensure synthetic data is generated:

```bash
python scripts/generate_user_profiles.py
python scripts/generate_vitals.py
python scripts/generate_symptoms.py
python scripts/generate_sleep_stress.py
python scripts/generate_activity_logs.py
python scripts/generate_food_logs.py
python scripts/generate_medication_logs.py
```

## Running the Dashboard

Start the Streamlit app:

```bash
streamlit run app.py
```

The dashboard will open in your default web browser at `http://localhost:8501`

## Data Sources

The dashboard uses synthetic health data from:

- `synthetic_data/user_profiles.json` - Patient demographics
- `synthetic_data/vitals_logs.csv` - Blood pressure, glucose, heart rate
- `synthetic_data/symptom_logs.json` - Symptom tracking
- `synthetic_data/sleep_stress_logs.json` - Sleep and stress data
- `synthetic_data/activity_logs.json` - Physical activity metrics

## Usage

1. **Select a Patient**: Use the sidebar to choose a patient ID
2. **View Profile**: Check patient demographics and conditions
3. **Set Date Range**: Filter data by selecting start and end dates
4. **Analyze Trends**: Review interactive charts for various health metrics
5. **Check Recommendations**: View personalized health recommendations at the bottom

## Health Metrics Explained

### Blood Pressure

- **Normal**: <120/80 mmHg
- **Elevated**: 120-129/<80 mmHg
- **High**: ≥140/90 mmHg

### Blood Glucose (Fasting)

- **Normal**: <100 mg/dL
- **Pre-diabetes**: 100-125 mg/dL
- **Diabetes**: ≥126 mg/dL

### Physical Activity

- **Target**: 10,000 steps/day
- **Moderate**: 5,000-10,000 steps/day
- **Low**: <5,000 steps/day

## Technologies Used

- **Streamlit**: Web application framework
- **Plotly**: Interactive data visualizations
- **Pandas**: Data manipulation and analysis
- **Python 3.8+**: Core programming language

## License

For demonstration purposes only.

## Author

AI-Ignite Health Dashboard © 2026
