
import streamlit as st
import pandas as pd
import json
from pathlib import Path



if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []


# Load trained ML model
with open(Path(__file__).parent / "student_performance_model.json", encoding="utf-8") as file:
    model_data = json.load(file)


def predict_tree(tree, features):
    node = 0

    while tree["left"][node] != -1:
        feature_index = tree["feature"][node]
        threshold = tree["threshold"][node]

        if features[feature_index] <= threshold:
            node = tree["left"][node]
        else:
            node = tree["right"][node]

    return tree["value"][node]


def predict_forest(model_data, features):
    predictions = []

    for tree in model_data["trees"]:
        predictions.append(predict_tree(tree, features))

    return sum(predictions) / len(predictions)



# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)

# -------------------------------
# LOAD MACHINE LEARNING MODEL
# -------------------------------

# Load trained ML model
with open(Path(__file__).parent / "student_performance_model.json", encoding="utf-8") as file:
    model = json.load(file)


    print(type(model))
print(model.keys() if isinstance(model, dict) else "Model is not a dictionary")


# -------------------------------
# SESSION HISTORY
# -------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------------
# SIDEBAR NAVIGATION
# -------------------------------

st.sidebar.title("🎓 Student Predictor")
st.sidebar.write("Machine Learning Project")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "Student Prediction",
        "Prediction History",
        "Model Performance"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Built using Python & Machine Learning")

# =================================
# PAGE 1: HOME
# =================================

if page == "Home":


    st.title("🎓 Student Performance Predictor")

    st.markdown(
        """
        ### Welcome to the Student Performance Prediction System!

        An intelligent Machine Learning application that estimates
        students' final academic performance using their academic data.
        """
    )

    st.divider()

    st.subheader("📊 Project Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("ML Algorithm", "Random Forest")

    with col2:
        st.metric("Model R² Score", "85.37%")

    with col3:
        st.metric("Input Features", "6")

    st.divider()

    st.subheader("🚀 Application Features")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("📝 Student Prediction")
            st.write(
                "Enter academic details and estimate "
                "the student's final grade."
            )

        with st.container(border=True):
            st.subheader("📚 Prediction History")
            st.write(
                "View previous student predictions "
                "and download records."
            )

    with col2:
        with st.container(border=True):
            st.subheader("📈 Model Performance")
            st.write(
                "Explore evaluation metrics and "
                "feature importance."
            )

        with st.container(border=True):
            st.subheader("🤖 Machine Learning")
            st.write(
                "Powered by a trained Random Forest "
                "Regression model."
            )

    

    st.success("Select a page from the sidebar to get started.")

# =================================
# PAGE 2: STUDENT PREDICTION
# =================================


elif page == "Student Prediction":

    st.title("📝 Student Performance Prediction")

    st.write(
        "Enter the student's academic information "
        "to estimate their final examination grade."
    )

    st.divider()

    with st.form("student_form"):

        st.subheader("👤 Student Information")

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
                "Previous Class Failures",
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

        st.divider()

        st.subheader("📚 Previous Academic Grades")

        col3, col4 = st.columns(2)

        with col3:
            G1 = st.slider(
                "First Period Grade (G1)",
                0, 20, 12
            )

        with col4:
            G2 = st.slider(
                "Second Period Grade (G2)",
                0, 20, 13
            )

        st.divider()

        submitted = st.form_submit_button(
            "🔮 Predict Final Grade",
            use_container_width=True
        )

    if submitted:

        prediction = predict_forest(
            model_data,
            [age, studytime, failures, absences, G1, G2]
        )

        prediction = max(0, min(20, prediction))

        # Save prediction in session history
        st.session_state.prediction_history.append({
            "Age": age,
            "Studytime": studytime,
            "Failures": failures,
            "Absences": absences,
            "G1": G1,
            "G2": G2,
            "Predicted G3": round(prediction, 2)
        })

        st.divider()

        st.subheader("🎯 Prediction Result")

        st.metric(
            "Estimated Final Grade (G3)",
            f"{prediction:.2f} / 20"
        )

        st.progress(prediction / 20)

        if prediction >= 15:
            st.success("🌟 Excellent predicted performance!")

        elif prediction >= 10:
            st.info("👍 Good predicted performance!")

        else:
            st.warning(
                "📖 The student may need additional academic support."
            )

        st.success("Prediction successfully saved to history!")

        st.caption(
            "Note: This is a machine learning estimate, "
            "not a guaranteed final examination result."
        )


# =================================
# PAGE 3: PREDICTION HISTORY
# =================================


elif page == "Prediction History":

    st.title("Prediction History")

    history = st.session_state.prediction_history

    if history:

        df_history = pd.DataFrame(history)

        st.subheader("All Student Predictions")

        st.dataframe(df_history, use_container_width=True)

        st.subheader("Prediction Chart")

        st.bar_chart(
            df_history.set_index(df_history.index)["Predicted G3"]
        )

        csv = df_history.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Prediction History",
            csv,
            "prediction_history.csv",
            "text/csv"
        )

    else:
        st.info("No predictions available yet. Make a prediction first.")


# =================================
# PAGE 4: MODEL PERFORMANCE
# =================================


elif page == "Model Performance":

    st.title("📈 Model Performance")

    st.write("Evaluation results of the trained ML model.")

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("MAE", "1.04")
    col2.metric("RMSE", "1.73")
    col3.metric("R² Score", "85.37%")

    st.caption(
        "Algorithm: Random Forest Regressor | "
        "Training split: 80% | Testing split: 20%"
    )

    st.divider()

    st.subheader("Feature Usage Across 100 Trees")

    features = model_data["features"]

    feature_counts = [0] * len(features)

    for tree in model_data["trees"]:
        for feature_index in tree["feature"]:
            if feature_index >= 0:
                feature_counts[feature_index] += 1

    importance_df = pd.DataFrame({
        "Feature": features,
        "Split Frequency": feature_counts
    })

    importance_df = importance_df.sort_values(
        by="Split Frequency",
        ascending=False
    )

    st.bar_chart(
        importance_df.set_index("Feature")
    )

    st.dataframe(
        importance_df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Split frequency shows how often each feature is used "
        "in the decision trees. It is not the same as "
        "Scikit-learn's impurity-based feature importance."
    )









def predict_tree(tree, features):
    node = 0

    while tree["left"][node] != -1:
        feature_index = tree["feature"][node]
        threshold = tree["threshold"][node]

        if features[feature_index] <= threshold:
            node = tree["left"][node]
        else:
            node = tree["right"][node]

    return tree["value"][node]


def predict_forest(model_data, features):
    predictions = []

    for tree in model_data["trees"]:
        predictions.append(predict_tree(tree, features))

    return sum(predictions) / len(predictions)