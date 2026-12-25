
import streamlit as st
import pandas as pd
import pickle

# Load trained model
with open("student_performance_model.pkl", "rb") as file:
    model = pickle.load(file)

# Page configuration
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)

# Store prediction history
if "history" not in st.session_state:
    st.session_state.history = []

# Main application page
st.title("🎓 Student Performance Prediction")
st.write(
    "Predict a student's final academic grade using "
    "Machine Learning."
)

st.divider()

# Student input form
st.header("📝 Enter Student Details")

with st.form("student_form"):

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", 15, 25, 18)
        studytime = st.selectbox(
            "Weekly Study Time",
            [1, 2, 3, 4]
        )
        failures = st.number_input(
            "Past Class Failures", 0, 4, 0
        )

    with col2:
        absences = st.number_input(
            "Number of Absences", 0, 100, 4
        )
        G1 = st.slider("First Period Grade (G1)", 0, 20, 12)
        G2 = st.slider("Second Period Grade (G2)", 0, 20, 13)

    submitted = st.form_submit_button(
        "Predict Final Grade"
    )

# Prediction result
if submitted:

    input_data = pd.DataFrame(
        [[age, studytime, failures, absences, G1, G2]],
        columns=[
            "age", "studytime", "failures",
            "absences", "G1", "G2"
        ]
    )

    predicted_grade = float(model.predict(input_data)[0])

    st.session_state.history.append({
        "Age": age,
        "Studytime": studytime,
        "Failures": failures,
        "Absences": absences,
        "G1": G1,
        "G2": G2,
        "Predicted G3": round(predicted_grade, 2)
    })

    st.divider()
    st.header("📊 Prediction Result")

    st.metric(
        "Predicted Final Grade (G3)",
        f"{predicted_grade:.2f} / 20"
    )

    if predicted_grade >= 15:
        st.success("Excellent predicted performance!")
    elif predicted_grade >= 10:
        st.info("Good predicted performance!")
    else:
        st.warning("The student may need more academic support.")

# Prediction history
st.divider()
st.header("📚 Prediction History")

if st.session_state.history:

    history_df = pd.DataFrame(st.session_state.history)

    st.dataframe(history_df, use_container_width=True)

    csv = history_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Prediction History",
        data=csv,
        file_name="student_prediction_history.csv",
        mime="text/csv"
    )

else:
    st.info("No predictions made yet.")

# Model performance
st.divider()
st.header("📈 Model Performance")

col1, col2, col3 = st.columns(3)

col1.metric("MAE", "1.04")
col2.metric("RMSE", "1.73")
col3.metric("R² Score", "85.37%")

st.caption(
    "Algorithm: Random Forest Regressor | "
    "Training: 80% | Testing: 20%"
)
