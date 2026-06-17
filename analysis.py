import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path
import streamlit as st

# =====================================================
# INITIAL SYSTEM CONFIGURATION & THEMING
# =====================================================
st.set_page_config(
    page_title="AI Student Impact Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dark corporate presentation styling
st.markdown("""
    <style>
    .main {background-color: #0F172A; color: #F8FAFC;}
    div[data-testid="stMetricValue"] {color: #38BDF8; font-size: 32px;}
    h1, h2, h3 {color: #FFFFFF !important; font-family: 'Segoe UI', sans-serif;}
    </style>
    """, unsafe_allow_html=True)

# File Paths
DATA_FILE = "data/ai_student_impact_dataset (1).csv"
OUTPUT_FOLDER = Path("output")
OUTPUT_FOLDER.mkdir(exist_ok=True)

@st.cache_data
def load_and_process_data(file_path):
    df = pd.read_csv(file_path)
    # Feature Engineering
    df["GPA_Improvement"] = df["Post_Semester_GPA"] - df["Pre_Semester_GPA"]
    
    # Q2 Bins defined up to max weekly hours (168)
    bins = [0, 5, 10, 20, 168]
    labels = ["0-5 Hours", "5-10 Hours", "10-20 Hours", "20-40+ Hours"]
    df["AI_Usage_Group"] = pd.cut(df["Weekly_GenAI_Hours"], bins=bins, labels=labels, include_lowest=True)
    return df

# Load backend data safely
try:
    df = load_and_process_data(DATA_FILE)
except FileNotFoundError:
    st.error(f"Could not find the dataset at `{DATA_FILE}`. Please check your path.")
    st.stop()

# =====================================================
# SIDEBAR NAVIGATION & FILTERS
# =====================================================
st.sidebar.title("Navigation & Filters")
app_mode = st.sidebar.radio("Go To Page:", ["Overview & Executive Summary", "Question 1: Prompt Skills & GPA", "Question 2: Usage vs Skill Retention", "Question 3: Policies & Burnout"])

# Live Major filter to make the presentation dynamic
all_majors = ["All Majors"] + list(df["Major_Category"].unique())
selected_major = st.sidebar.selectbox("Filter Data by Major:", all_majors)

if selected_major != "All Majors":
    df_filtered = df[df["Major_Category"] == selected_major]
else:
    df_filtered = df

# =====================================================
# PAGE 1: OVERVIEW & EXECUTIVE SUMMARY
# =====================================================
if app_mode == "Overview & Executive Summary":
    st.title("📊 AI Impact On Higher Education Analytics Platform")
    st.subheader(f"Current View: {selected_major}")
    st.markdown("This software evaluates academic trajectories, skill degradation threats, and systemic student wellness risks.")
    
    # Executive KPIs row
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Cohort Size", f"{len(df_filtered):,}")
    col2.metric("Mean Weekly GenAI Hours", f"{df_filtered['Weekly_GenAI_Hours'].mean():.2f}h")
    col3.metric("Average Skill Retention Score", f"{df_filtered['Skill_Retention_Score'].mean():.1f}%")
    col4.metric("Average Net GPA Shift", f"{df_filtered['GPA_Improvement'].mean():+.3f}")
    
    st.markdown("---")
    st.info("💡 **Presentation Tip**: Use the left sidebar to swap between core analytical questions or segment results instantly by major.")

# =====================================================
# PAGE 2: QUESTION 1 (PROMPT SKILLS VS GPA)
# =====================================================
elif app_mode == "Question 1: Prompt Skills & GPA":
    st.header("📈 Does Prompt Engineering Skill Improve Academic Performance?")
    
    # Calculate Metrics
    q1 = df_filtered.groupby("Prompt_Engineering_Skill")["GPA_Improvement"].mean().reset_index()
    q1 = q1.sort_values(by="GPA_Improvement", ascending=False)
    
    # Modern Plotly Bar Chart
    fig1 = px.bar(
        q1, x="Prompt_Engineering_Skill", y="GPA_Improvement",
        title="Mean Semester GPA Shift relative to AI Prompt Experience",
        labels={"Prompt_Engineering_Skill": "Skill Level", "GPA_Improvement": "GPA Net Delta"},
        color="GPA_Improvement", color_continuous_scale="Viridis"
    )
    fig1.update_layout(template="plotly_dark", plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    
    # Explicitly set to 2 columns
    left, right = st.columns(2)
    with left:
        st.plotly_chart(fig1, use_container_width=True)
    with right:
        st.subheader("Executive Insights")
        st.write("This metric traces the delta between final grades and entry scores.")
        st.dataframe(q1.set_index("Prompt_Engineering_Skill").style.format("{:+.3f}"))

# =====================================================
# PAGE 3: QUESTION 2 (AI USAGE VS RETENTION)
# =====================================================
elif app_mode == "Question 2: Usage vs Skill Retention":
    st.header("🧠 Does Heavy AI Usage Hurt Skill Retention?")
    
    q2 = df_filtered.groupby("AI_Usage_Group", observed=False)["Skill_Retention_Score"].mean().reset_index()
    
    # Interactive Smooth Line chart
    fig2 = px.line(
        q2, x="AI_Usage_Group", y="Skill_Retention_Score", markers=True,
        title="Long-term Skill Retention Score across Consumption Thresholds",
        labels={"AI_Usage_Group": "Weekly GenAI Hours", "Skill_Retention_Score": "Mean Retention %"}
    )
    fig2.update_traces(line_color='#38BDF8', line_width=4, marker=dict(size=10))
    fig2.update_layout(template="plotly_dark", plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    
    # Explicitly set to 2 columns
    left, right = st.columns(2)
    with left:
        st.plotly_chart(fig2, use_container_width=True)
    with right:
        st.subheader("Correlative Risk Matrix")
        st.write("Identifies potential systemic structural gaps where dependency replaces concept comprehension.")
        st.dataframe(q2.set_index("AI_Usage_Group").style.format("{:.2f}%"))

# =====================================================
# PAGE 4: QUESTION 3 (POLICIES VS BURNOUT)
# =====================================================
elif app_mode == "Question 3: Policies & Burnout":
    st.header("How Does Institutional Policy Affect Burnout?")
    
    # Normalized Crosstab calculation
    burnout_counts = pd.crosstab(
        df_filtered["Institutional_Policy"], df_filtered["Burnout_Risk_Level"], normalize="index"
    ).reset_index()
    
    # Melting dataset into long format for easier interactive plotting 
    burnout_melt = pd.melt(burnout_counts, id_vars="Institutional_Policy", value_name="Percentage")
    # Convert proportions to clean percentages for display
    burnout_melt["Percentage"] = burnout_melt["Percentage"] * 100
    
    # Interactive Grouped Bar Chart
    fig3 = px.bar(
        burnout_melt, x="Institutional_Policy", y="Percentage", color="Burnout_Risk_Level",
        barmode="group", title="Student Body Burnout Exposure segmented by Institutional Framework",
        labels={"Percentage": "Relative Distribution Profile (%)"},
        color_discrete_map={"Low": "#4ADE80", "Medium": "#FBBF24", "High": "#F87171"}
    )
    fig3.update_layout(template="plotly_dark", plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    
    # Explicitly set to 2 columns
    left, right = st.columns(2)
    with left:
        st.plotly_chart(fig3, use_container_width=True)
    with right:
        st.subheader("Policy Evaluation")
        st.write("Evaluates the administrative climate and how rigid guidelines correlate with student mental exhaustion scores.")
        st.dataframe(burnout_counts.set_index("Institutional_Policy").map(lambda x: f"{x*100:.1f}%"))
