# Student Performance Prediction | Machine Learning

## Project Overview
Student Performance Prediction is a Machine Learning application that predicts a student's final academic grade (G3) using academic and personal information.

The project uses a Random Forest Regressor trained on student performance data and provides an interactive interface using Streamlit.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- JSON

## Input Features
- Age
- Weekly Study Time
- Previous Class Failures
- Number of Absences
- First Period Grade (G1)
- Second Period Grade (G2)

## Machine Learning Algorithm
Random Forest Regression

## Model Evaluation Results

| Metric | Result |
|---|---:|
| MAE | 1.04 |
| MSE | 3.00 |
| RMSE | 1.73 |
| R² Score | 85.37% |

## Application Features
1. Home Dashboard
2. Student Performance Prediction
3. Prediction History
4. Model Performance Dashboard
5. Feature Usage Visualization
6. CSV Download

## Project Structure

```text
student-performance-prediction/
│
├── app.py/
│   ├── app.py
│   ├── student_performance_model.json
│   ├── test_prediction.py
│   └── check_model.py
│
├── datasets/
├── models/
├── notebooks/
├── train_model.py
├── data_visualization.py
├── feature_selection.py
├── requirements.txt
└── README.md
```

## How to Run

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Navigate to the application folder:

```bash
cd app.py
```

4. Run Streamlit:

```bash
python -m streamlit run app.py
```

## Project Objective
To demonstrate how Machine Learning can be used to estimate student academic performance and help identify students who may need additional academic support.

## Author
AI/ML Internship Portfolio Project

