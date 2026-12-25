print("Student Performance Prediction")

print("Welcome to my first AI/ML project!")



student_name = "Rahul"
study_hours = 5
attendance = 85
previous_marks = 70

print(student_name)
print(study_hours)
print(attendance)
print(previous_marks)

name = "Rahul"
marks = 85
percentage = 85.5
passed = True

print(type(name))
print(type(marks))
print(type(percentage))
print(type(passed))


a = 20
b = 10

print(a + b)
print(a - b)
print(a * b)
print(a / b)



marks = 65

if marks >= 40:
    print("Student Passed")
else:
    print("Student Failed")

    student_marks = [65, 75, 80, 90, 55]

student_marks = [65, 75, 80, 90, 55]

print(student_marks)
print(student_marks[0])
print(student_marks[2])

marks = [65, 75, 80, 90, 55]

for mark in marks:
    print(mark)


def calculate_average(a, b, c):
    average = (a + b + c) / 3
    return average

result = calculate_average(70, 80, 90)

print(result)














import streamlit as st
import pandas as pd
import json
from pathlib import Path


# Load trained ML model
with open(Path(__file__).parent / "student_performance_model.json", encoding="utf-8") as file:
    model = json.load(file)

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)

# Store prediction history
if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar navigation
st.sidebar.title("🎓 Student Predictor")
st.sidebar.write("Machine Learning Application")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Student Prediction",
        "Prediction History",
        "Model Performance"
    ]
)

# Home page
if page == "Home":

    st.title("🎓 Student Performance Prediction")

    st.subheader(
        "Predict Academic Performance Using Machine Learning"
    )

    st.write(
        "Welcome to the Student Performance Prediction System. "
        "This application uses a Machine Learning model to estimate "
        "a student's final academic grade based on academic details."
    )

    st.divider()

    st.header("📌 About This Project")

    st.write(
        "The main objective of this project is to predict "
        "students' final grades using their previous academic "
        "performance, study time, failures and absences."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Algorithm", "Random Forest")
    col2.metric("Input Features", "6")
    col3.metric("Target Grade", "G3")

    st.divider()

    st.header("🚀 What Can You Do?")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "📝 Student Prediction\n\n"
            "Enter student details and predict the final grade."
        )

    with col2:
        st.info(
            "📊 Model Performance\n\n"
            "Explore the evaluation metrics of the trained model."
        )

    st.success(
        "Start by selecting Student Prediction "
        "from the sidebar."
    )


# Student Prediction Page

elif page == "Student Prediction":

    st.title("📝 Student Prediction")

    st.write(
        "Enter the student's academic details "
        "to predict their final grade."
    )

    st.divider()

    st.subheader("Student Information")

    with st.form("student_prediction_form"):

        col1, col2 = st.columns(2)

        with col1:
            age = st.number_input(
                "Student Age",
                min_value=15,
                max_value=25,
                value=18
            )

            studytime = st.selectbox(
                "Weekly Study Time",
                [1, 2, 3, 4],
                format_func=lambda x: {
                    1: "Less than 2 hours",
                    2: "2 to 5 hours",
                    3: "5 to 10 hours",
                    4: "More than 10 hours"
                }[x]
            )

            failures = st.number_input(
                "Past Class Failures",
                min_value=0,
                max_value=4,
                value=0
            )

        with col2:
            absences = st.number_input(
                "Number of Absences",
                min_value=0,
                max_value=100,
                value=4
            )

            G1 = st.slider(
                "First Period Grade (G1)",
                0, 20, 12
            )

            G2 = st.slider(
                "Second Period Grade (G2)",
                0, 20, 13
            )

        predict_button = st.form_submit_button(
            "🔮 Predict Final Grade",
            use_container_width=True

        )

    if predict_button:

        input_data = pd.DataFrame(
            [[age, studytime, failures, absences, G1, G2]],
            columns=[
                "age",
                "studytime",
                "failures",
                "absences",
                "G1",
                "G2"
            ]
        )

        prediction = float(model.predict(input_data)[0])
         # Save prediction details
        st.session_state.history.append({
    "Age": age,
    "Study Time": studytime,
    "Failures": failures,
    "Absences": absences,
    "G1": G1,
    "G2": G2,
    "Predicted G3": round(prediction, 2)
})
        st.divider()

        st.subheader("🎯 Prediction Result")

        st.metric(
            "Predicted Final Grade",
            f"{prediction:.2f} / 20"
        )

        if prediction >= 15:
            st.success("Excellent predicted performance!")
        elif prediction >= 10:
            st.info("Good predicted performance!")
        else:
            st.warning("The student may need additional academic support.")


# Prediction History Page
elif page == "Prediction History":

    st.title("📚 Prediction History")

    st.write(
        "View all student performance predictions "
        "made during your current session."
    )

    st.divider()

    if st.session_state.history:

        history_df = pd.DataFrame(
            st.session_state.history
        )

        # Display total predictions
        st.metric(
            "Total Predictions",
            len(history_df)
        )

        st.subheader("Student Prediction Records")

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        # Download CSV
        csv = history_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇️ Download Prediction History",
            data=csv,
            file_name="student_prediction_history.csv",
            mime="text/csv"
        )

        # Clear history
        if st.button("🗑️ Clear Prediction History"):
            st.session_state.history = []
            st.rerun()

    else:

        st.info(
            "No prediction records available yet. "
            "Go to Student Prediction and make a prediction first."
        )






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



    st.divider()

st.subheader("📈 Model Performance")

col1, col2, col3 = st.columns(3)

col1.metric("MAE", "1.04")
col2.metric("RMSE", "1.73")
col3.metric("R² Score", "85.37%")

st.caption(
    "Model: Random Forest Regressor | "
    "Training split: 80% | Testing split: 20%"
)






import streamlit as st
import pandas as pd
import json
from pathlib import Path

# Load trained model
with open(Path(__file__).parent / "student_performance_model.json", encoding="utf-8") as file:
    model = json.load(file)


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




page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Student Prediction",
        "Prediction History",
        "Model Performance"
    ]
)
if page == "Home":
    st.title("Home Page")

elif page == "Student Prediction":
    st.title("Student Prediction Page")

elif page == "Prediction History":
    st.title("Prediction History Page")

elif page == "Model Performance":
    st.title("Model Performance Page")






# PAGE 1
if page == "Home":
    st.title("🎓 Student Performance Prediction")
    st.write("Welcome to the Student Performance Prediction System.")

# PAGE 2
elif page == "Student Prediction":
    st.title("📝 Student Prediction")
    # Put all student prediction code here

# PAGE 3
elif page == "Prediction History":
    st.title("📚 Prediction History")
    # Put all history code here

# PAGE 4
elif page == "Model Performance":
    st.title("📈 Model Performance")
    # Put all model performance code here