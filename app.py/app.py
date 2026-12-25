
import pandas as pd
import streamlit as st
import json
from pathlib import Path

if "history" not in st.session_state:
    st.session_state.history = []

# Load trained machine learning model
# (random forest exported to JSON, so scikit-learn is not needed to run the app)
with open(Path(__file__).parent / "student_performance_model.json", encoding="utf-8") as file:
    model = json.load(file)


def predict(student):
    """Average the prediction of every decision tree in the forest."""
    row = [student[name] for name in model["features"]]
    total = 0
    for tree in model["trees"]:
        node = 0
        while tree["left"][node] != -1:  # -1 marks a leaf
            go_left = row[tree["feature"][node]] <= tree["threshold"][node]
            node = tree["left"][node] if go_left else tree["right"][node]
        total += tree["value"][node]
    return total / len(model["trees"])

#python -m streamlit run app.py/app.py
# Page configuration
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="centered"
)

# App title
st.title("🎓 Student Performance Prediction")
st.write("Predict a student's final academic grade using Machine Learning.")

st.divider()

# Input fields
st.subheader("Enter Student Details")

age = st.number_input("Age", min_value=15, max_value=22, value=18)

studytime = st.selectbox(
    "Weekly Study Time",
    [1, 2, 3, 4]
)

failures = st.number_input(
    "Past Class Failures",
    min_value=0,
    max_value=3,
    value=0
)

absences = st.number_input(
    "Number of Absences",
    min_value=0,
    value=0
)

G1 = st.slider("First Period Grade (G1)", 0, 20, 10)

G2 = st.slider("Second Period Grade (G2)", 0, 20, 10)

# Prediction button

if st.button("Predict Final Grade"):

    predicted_grade = predict({
        'age': age,
        'studytime': studytime,
        'failures': failures,
        'absences': absences,
        'G1': G1,
        'G2': G2
    })

    st.success(
        f"Predicted Final Grade (G3): {predicted_grade:.2f} / 20"
    )

    if predicted_grade >= 15:
        st.write("🌟 Excellent Performance!")

    elif predicted_grade >= 10:
        st.write("👍 Good Performance!")

    else:
        st.write("📚 Needs More Improvement!")


st.divider()

st.subheader("📊 Prediction History")

if st.session_state.history:
    history_df = pd.DataFrame(st.session_state.history)
    st.dataframe(history_df, use_container_width=True)

    csv = history_df.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="Download Prediction History",
        data=csv,
        file_name="student_prediction_history.csv",
        mime="text/csv"
    )
else:
    st.info("No predictions made yet.")