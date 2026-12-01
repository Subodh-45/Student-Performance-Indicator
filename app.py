import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)

model = joblib.load(
    Path(__file__).parent / "student_performance_model.pkl"
)

st.title("🎓 Student Performance Prediction System")

st.write("Machine Learning Based Academic Performance Analysis")

st.sidebar.header("Student Details")

hours = st.sidebar.slider("Hours Studied", 1, 9, 7)

scores = st.sidebar.slider("Previous Scores", 40, 99, 85)

activities = st.sidebar.selectbox(
    "Extracurricular Activities", ["Yes", "No"]
)

sleep = st.sidebar.slider("Sleep Hours", 4, 9, 8)

papers = st.sidebar.slider(
    "Sample Question Papers Practiced", 0, 9, 5
)

activity_value = 1 if activities == "Yes" else 0

if st.sidebar.button("Predict Performance"):

    student = pd.DataFrame({
        "Hours Studied": [hours],
        "Previous Scores": [scores],
        "Extracurricular Activities": [activity_value],
        "Sleep Hours": [sleep],
        "Sample Question Papers Practiced": [papers]
    })

    prediction = float(model.predict(student)[0])

    if prediction >= 80:
        category = "Excellent"
    elif prediction >= 60:
        category = "Good"
    elif prediction >= 40:
        category = "Average"
    else:
        category = "Needs Improvement"

    col1, col2 = st.columns(2)

    col1.metric("Predicted Performance", f"{prediction:.2f}")
    col2.metric("Performance Category", category)

    st.progress(max(0.0, min(prediction / 100, 1.0)))

    st.subheader("Performance Comparison")

    chart_data = pd.DataFrame({
        "Score": [scores, prediction]
    }, index=["Previous Score", "Predicted Score"])

    st.bar_chart(chart_data)

    st.subheader("Study Recommendations")

    if hours < 5:
        st.info("Consider increasing your study time.")

    if sleep < 7:
        st.info("Maintain a healthy sleep schedule.")

    if papers < 5:
        st.info("Practice more sample question papers.")

    if activities == "No":
        st.info("Consider extracurricular activities.")

    if prediction >= 80:
        st.success("Maintain consistent study habits.")

    st.caption("Prediction is a model estimate. Categories and recommendations are illustrative.")

else:
    st.info("Enter student details and click Predict Performance.")

st.divider()
st.caption("Student Performance Prediction | Machine Learning Project")