"""
AI-Ignite Health Dashboard
A comprehensive health monitoring dashboard for diabetes and hypertension patients
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from pathlib import Path
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="AI-Ignite Health Dashboard",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 48px;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 20px 0;
    }
    .sub-header {
        font-size: 24px;
        color: #555;
        text-align: center;
        padding-bottom: 30px;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# Data loading functions
@st.cache_data
def load_data():
    """Load all synthetic health data"""
    data_dir = Path("synthetic_data")
    
    # Load vitals (CSV)
    vitals_df = pd.read_csv(data_dir / "vitals_logs.csv")
    vitals_df['date'] = pd.to_datetime(vitals_df['date'])
    
    # Load user profiles (JSON)
    with open(data_dir / "user_profiles.json", 'r') as f:
        users = json.load(f)
    users_df = pd.DataFrame(users)
    
    # Load symptoms (JSON)
    with open(data_dir / "symptom_logs.json", 'r') as f:
        symptoms = json.load(f)
    symptoms_df = pd.DataFrame(symptoms)
    symptoms_df['date'] = pd.to_datetime(symptoms_df['date'])
    
    # Load sleep/stress (JSON)
    with open(data_dir / "sleep_stress_logs.json", 'r') as f:
        sleep_stress = json.load(f)
    sleep_df = pd.DataFrame(sleep_stress)
    sleep_df['date'] = pd.to_datetime(sleep_df['date'])
    
    # Load activity logs (JSON)
    with open(data_dir / "activity_logs.json", 'r') as f:
        activity = json.load(f)
    activity_df = pd.DataFrame(activity)
    activity_df['date'] = pd.to_datetime(activity_df['date'])
    
    return vitals_df, users_df, symptoms_df, sleep_df, activity_df

# Load data
vitals_df, users_df, symptoms_df, sleep_df, activity_df = load_data()

# Header
st.markdown('<div class="main-header">🏥 AI-Ignite Health Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Comprehensive Health Monitoring for Diabetes & Hypertension</div>', unsafe_allow_html=True)

# Sidebar - User Selection
st.sidebar.title("🔍 Patient Selection")
user_ids = sorted(vitals_df['user_id'].unique())
selected_user = st.sidebar.selectbox("Select Patient ID", user_ids, index=0)

# Get user profile info
user_info = users_df[users_df['user_id'] == selected_user].iloc[0]

# Sidebar - User Info Card
st.sidebar.markdown("---")
st.sidebar.markdown("### 👤 Patient Profile")
st.sidebar.write(f"**Age:** {user_info['age']} years")
st.sidebar.write(f"**Gender:** {user_info['gender'].capitalize()}")
st.sidebar.write(f"**Conditions:** {', '.join(user_info['conditions'])}")
st.sidebar.write(f"**Activity Level:** {user_info['activity_level'].capitalize()}")
st.sidebar.write(f"**Diet:** {user_info['diet_preference'].capitalize()}")

# Date range filter
st.sidebar.markdown("---")
st.sidebar.markdown("### 📅 Date Range")
user_vitals = vitals_df[vitals_df['user_id'] == selected_user].copy()
min_date = user_vitals['date'].min().date()
max_date = user_vitals['date'].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Filter data by date range
if len(date_range) == 2:
    start_date, end_date = date_range
    user_vitals = user_vitals[
        (user_vitals['date'].dt.date >= start_date) & 
        (user_vitals['date'].dt.date <= end_date)
    ]

# Key Metrics Summary
st.markdown("## 📊 Key Health Metrics Summary")
col1, col2, col3, col4 = st.columns(4)

with col1:
    avg_systolic = user_vitals['systolic_bp'].mean()
    st.metric(
        label="Avg Systolic BP",
        value=f"{avg_systolic:.0f} mmHg",
        delta=f"{user_vitals['systolic_bp'].iloc[-1] - user_vitals['systolic_bp'].iloc[0]:.0f}" if len(user_vitals) > 1 else None
    )

with col2:
    avg_diastolic = user_vitals['diastolic_bp'].mean()
    st.metric(
        label="Avg Diastolic BP",
        value=f"{avg_diastolic:.0f} mmHg",
        delta=f"{user_vitals['diastolic_bp'].iloc[-1] - user_vitals['diastolic_bp'].iloc[0]:.0f}" if len(user_vitals) > 1 else None
    )

with col3:
    avg_fasting_glucose = user_vitals['fasting_glucose'].mean()
    st.metric(
        label="Avg Fasting Glucose",
        value=f"{avg_fasting_glucose:.0f} mg/dL",
        delta=f"{user_vitals['fasting_glucose'].iloc[-1] - user_vitals['fasting_glucose'].iloc[0]:.0f}" if len(user_vitals) > 1 else None
    )

with col4:
    avg_pp_glucose = user_vitals['postprandial_glucose'].mean()
    st.metric(
        label="Avg PP Glucose",
        value=f"{avg_pp_glucose:.0f} mg/dL",
        delta=f"{user_vitals['postprandial_glucose'].iloc[-1] - user_vitals['postprandial_glucose'].iloc[0]:.0f}" if len(user_vitals) > 1 else None
    )

st.markdown("---")

# Main Charts Section
st.markdown("## 📈 Health Trends Over Time")

# Row 1: Blood Pressure Trends
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🩺 Blood Pressure Monitoring")
    
    # Create blood pressure chart with both systolic and diastolic
    fig_bp = go.Figure()
    
    # Add systolic BP
    fig_bp.add_trace(go.Scatter(
        x=user_vitals['date'],
        y=user_vitals['systolic_bp'],
        name='Systolic BP',
        mode='lines+markers',
        line=dict(color='#ff6b6b', width=3),
        marker=dict(size=6)
    ))
    
    # Add diastolic BP
    fig_bp.add_trace(go.Scatter(
        x=user_vitals['date'],
        y=user_vitals['diastolic_bp'],
        name='Diastolic BP',
        mode='lines+markers',
        line=dict(color='#4ecdc4', width=3),
        marker=dict(size=6)
    ))
    
    # Add reference lines for hypertension thresholds
    fig_bp.add_hline(y=140, line_dash="dash", line_color="red", 
                     annotation_text="High BP Threshold (140)", annotation_position="right")
    fig_bp.add_hline(y=90, line_dash="dash", line_color="orange",
                     annotation_text="High BP Threshold (90)", annotation_position="right")
    fig_bp.add_hline(y=120, line_dash="dot", line_color="green",
                     annotation_text="Normal BP (120)", annotation_position="right")
    fig_bp.add_hline(y=80, line_dash="dot", line_color="lightgreen",
                     annotation_text="Normal BP (80)", annotation_position="right")
    
    fig_bp.update_layout(
        xaxis_title="Date",
        yaxis_title="Blood Pressure (mmHg)",
        hovermode='x unified',
        height=400,
        showlegend=True,
        legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01)
    )
    
    st.plotly_chart(fig_bp, use_container_width=True)

with col2:
    st.markdown("### 💉 Blood Glucose Levels")
    
    # Create glucose chart
    fig_glucose = go.Figure()
    
    # Add fasting glucose
    fig_glucose.add_trace(go.Scatter(
        x=user_vitals['date'],
        y=user_vitals['fasting_glucose'],
        name='Fasting Glucose',
        mode='lines+markers',
        line=dict(color='#a29bfe', width=3),
        marker=dict(size=6),
        fill='tonexty'
    ))
    
    # Add postprandial glucose
    fig_glucose.add_trace(go.Scatter(
        x=user_vitals['date'],
        y=user_vitals['postprandial_glucose'],
        name='Post-Meal Glucose',
        mode='lines+markers',
        line=dict(color='#fd79a8', width=3),
        marker=dict(size=6)
    ))
    
    # Add reference lines for diabetes thresholds
    fig_glucose.add_hline(y=126, line_dash="dash", line_color="red",
                          annotation_text="Diabetes Threshold (126)", annotation_position="right")
    fig_glucose.add_hline(y=100, line_dash="dot", line_color="green",
                          annotation_text="Normal (<100)", annotation_position="right")
    fig_glucose.add_hline(y=140, line_dash="dash", line_color="orange",
                          annotation_text="High Post-Meal (140)", annotation_position="right")
    
    fig_glucose.update_layout(
        xaxis_title="Date",
        yaxis_title="Blood Glucose (mg/dL)",
        hovermode='x unified',
        height=400,
        showlegend=True,
        legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01)
    )
    
    st.plotly_chart(fig_glucose, use_container_width=True)

st.markdown("---")

# Row 2: Heart Rate and Combined Vitals
col1, col2 = st.columns(2)

with col1:
    st.markdown("### ❤️ Heart Rate Monitoring")
    
    fig_hr = go.Figure()
    
    fig_hr.add_trace(go.Scatter(
        x=user_vitals['date'],
        y=user_vitals['heart_rate'],
        name='Heart Rate',
        mode='lines+markers',
        line=dict(color='#ff6348', width=3),
        marker=dict(size=6),
        fill='tozeroy',
        fillcolor='rgba(255, 99, 72, 0.2)'
    ))
    
    # Add reference lines
    fig_hr.add_hline(y=100, line_dash="dash", line_color="red",
                     annotation_text="High (>100 bpm)", annotation_position="right")
    fig_hr.add_hline(y=60, line_dash="dash", line_color="orange",
                     annotation_text="Low (<60 bpm)", annotation_position="right")
    
    fig_hr.update_layout(
        xaxis_title="Date",
        yaxis_title="Heart Rate (bpm)",
        hovermode='x unified',
        height=400
    )
    
    st.plotly_chart(fig_hr, use_container_width=True)

with col2:
    st.markdown("### 📊 Combined Health Score")
    
    # Calculate a health score based on vitals (normalized)
    user_vitals_copy = user_vitals.copy()
    
    # Normalize BP (120/80 is ideal, higher is worse)
    user_vitals_copy['bp_score'] = 100 - ((user_vitals_copy['systolic_bp'] - 120).abs() + 
                                           (user_vitals_copy['diastolic_bp'] - 80).abs())
    
    # Normalize glucose (100 is ideal for fasting, higher is worse)
    user_vitals_copy['glucose_score'] = 100 - ((user_vitals_copy['fasting_glucose'] - 100).abs() * 0.5)
    
    # Normalize heart rate (70 is ideal, deviation is worse)
    user_vitals_copy['hr_score'] = 100 - (user_vitals_copy['heart_rate'] - 70).abs()
    
    # Overall health score (average of all scores, capped at 0-100)
    user_vitals_copy['health_score'] = (
        (user_vitals_copy['bp_score'] + user_vitals_copy['glucose_score'] + user_vitals_copy['hr_score']) / 3
    ).clip(0, 100)
    
    fig_score = go.Figure()
    
    fig_score.add_trace(go.Scatter(
        x=user_vitals_copy['date'],
        y=user_vitals_copy['health_score'],
        name='Health Score',
        mode='lines+markers',
        line=dict(color='#2ecc71', width=3),
        marker=dict(size=6),
        fill='tozeroy',
        fillcolor='rgba(46, 204, 113, 0.2)'
    ))
    
    fig_score.update_layout(
        xaxis_title="Date",
        yaxis_title="Health Score (0-100)",
        hovermode='x unified',
        height=400,
        yaxis=dict(range=[0, 100])
    )
    
    st.plotly_chart(fig_score, use_container_width=True)

st.markdown("---")

# Row 3: Lifestyle Metrics
st.markdown("## 🏃 Lifestyle & Wellness Metrics")

user_sleep = sleep_df[sleep_df['user_id'] == selected_user].copy()
user_activity = activity_df[activity_df['user_id'] == selected_user].copy()

if len(date_range) == 2:
    user_sleep = user_sleep[
        (user_sleep['date'].dt.date >= start_date) & 
        (user_sleep['date'].dt.date <= end_date)
    ]
    user_activity = user_activity[
        (user_activity['date'].dt.date >= start_date) & 
        (user_activity['date'].dt.date <= end_date)
    ]

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 😴 Sleep Duration & Stress Levels")
    
    # Convert stress_level to numeric (low=3, medium=5, high=8)
    stress_map = {'low': 3, 'medium': 5, 'high': 8}
    user_sleep_copy = user_sleep.copy()
    user_sleep_copy['stress_numeric'] = user_sleep_copy['stress_level'].map(stress_map)
    
    fig_sleep = make_subplots(specs=[[{"secondary_y": True}]])
    
    fig_sleep.add_trace(
        go.Bar(
            x=user_sleep_copy['date'],
            y=user_sleep_copy['sleep_hours'],
            name='Sleep Duration',
            marker_color='#6c5ce7'
        ),
        secondary_y=False
    )
    
    fig_sleep.add_trace(
        go.Scatter(
            x=user_sleep_copy['date'],
            y=user_sleep_copy['stress_numeric'],
            name='Stress Level',
            mode='lines+markers',
            line=dict(color='#e17055', width=3),
            marker=dict(size=8),
            text=user_sleep_copy['stress_level'],
            hovertemplate='%{text}<extra></extra>'
        ),
        secondary_y=True
    )
    
    # Add recommended sleep line
    fig_sleep.add_hline(y=7, line_dash="dash", line_color="green",
                        annotation_text="Recommended (7-8 hrs)", secondary_y=False)
    
    fig_sleep.update_xaxes(title_text="Date")
    fig_sleep.update_yaxes(title_text="Sleep Duration (hours)", secondary_y=False)
    fig_sleep.update_yaxes(title_text="Stress Level", secondary_y=True, range=[0, 10])
    
    fig_sleep.update_layout(height=400, hovermode='x unified')
    
    st.plotly_chart(fig_sleep, use_container_width=True)

with col2:
    st.markdown("### 🏃 Physical Activity")
    
    # Aggregate activity duration by date
    activity_by_date = user_activity.groupby('date')['duration_minutes'].sum().reset_index()
    
    fig_activity = go.Figure()
    
    fig_activity.add_trace(go.Bar(
        x=activity_by_date['date'],
        y=activity_by_date['duration_minutes'],
        name='Activity Duration',
        marker_color='#00b894',
        yaxis='y',
        hovertemplate='%{y} minutes<extra></extra>'
    ))
    
    # Add recommended activity line (150 minutes per week = ~30 min/day)
    fig_activity.add_hline(y=30, line_dash="dash", line_color="green",
                           annotation_text="Target: 30 min/day")
    
    fig_activity.update_layout(
        xaxis_title="Date",
        yaxis_title="Duration (minutes)",
        height=400,
        hovermode='x unified'
    )
    
    st.plotly_chart(fig_activity, use_container_width=True)

st.markdown("---")

# Symptoms Analysis
st.markdown("## 🩹 Symptom Tracking")

user_symptoms = symptoms_df[symptoms_df['user_id'] == selected_user].copy()

if len(date_range) == 2:
    user_symptoms = user_symptoms[
        (user_symptoms['date'].dt.date >= start_date) & 
        (user_symptoms['date'].dt.date <= end_date)
    ]

if len(user_symptoms) > 0:
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📅 Symptom Timeline")
        
        # Explode symptoms list for better visualization
        symptoms_exploded = user_symptoms.explode('symptoms')
        symptom_counts = symptoms_exploded.groupby(['date', 'symptoms']).size().reset_index(name='count')
        
        fig_symptoms_time = px.scatter(
            symptom_counts,
            x='date',
            y='symptoms',
            size='count',
            color='symptoms',
            size_max=20,
            height=400
        )
        
        fig_symptoms_time.update_layout(
            xaxis_title="Date",
            yaxis_title="Symptom Type",
            showlegend=False
        )
        
        st.plotly_chart(fig_symptoms_time, use_container_width=True)
    
    with col2:
        st.markdown("### 📊 Symptom Frequency")
        
        # Count symptom occurrences
        all_symptoms = []
        for symptoms_list in user_symptoms['symptoms']:
            all_symptoms.extend(symptoms_list)
        
        symptom_freq = pd.Series(all_symptoms).value_counts()
        
        fig_symptom_freq = px.bar(
            x=symptom_freq.values,
            y=symptom_freq.index,
            orientation='h',
            labels={'x': 'Frequency', 'y': 'Symptom'},
            color=symptom_freq.values,
            color_continuous_scale='Reds',
            height=400
        )
        
        fig_symptom_freq.update_layout(showlegend=False)
        
        st.plotly_chart(fig_symptom_freq, use_container_width=True)
else:
    st.info("No symptoms recorded for the selected date range.")

st.markdown("---")

# Footer with health recommendations
st.markdown("## 💡 Health Recommendations")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🩺 Blood Pressure")
    avg_sys = user_vitals['systolic_bp'].mean()
    if avg_sys >= 140:
        st.error("⚠️ High blood pressure detected. Consult your doctor.")
    elif avg_sys >= 130:
        st.warning("⚠️ Elevated blood pressure. Monitor closely.")
    else:
        st.success("✅ Blood pressure is within normal range.")

with col2:
    st.markdown("### 💉 Blood Glucose")
    avg_fasting = user_vitals['fasting_glucose'].mean()
    if avg_fasting >= 126:
        st.error("⚠️ Diabetes range detected. Follow your treatment plan.")
    elif avg_fasting >= 100:
        st.warning("⚠️ Pre-diabetes range. Lifestyle changes recommended.")
    else:
        st.success("✅ Blood glucose is within normal range.")

with col3:
    st.markdown("### 🏃 Activity")
    if len(user_activity) > 0:
        # Calculate average daily activity duration
        activity_by_date = user_activity.groupby('date')['duration_minutes'].sum()
        avg_duration = activity_by_date.mean()
        
        if avg_duration >= 30:
            st.success(f"✅ Great! Avg {avg_duration:.0f} min/day")
        elif avg_duration >= 15:
            st.warning(f"⚠️ Avg {avg_duration:.0f} min/day. Try to increase activity.")
        else:
            st.error(f"⚠️ Low activity: {avg_duration:.0f} min/day. Increase physical activity.")
    else:
        st.info("No activity data available.")

st.markdown("---")
st.markdown(
    '<div style="text-align: center; color: #888; padding: 20px;">© 2026 AI-Ignite Health Dashboard | '
    'For demonstration purposes only</div>',
    unsafe_allow_html=True
)
