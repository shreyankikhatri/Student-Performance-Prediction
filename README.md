# Student Performance Prediction | Machine Learning

## Project Overview
This project uses Machine Learning to predict students' final academic grades based on their study habits, previous grades, absences, and academic performance.

The application uses a **Random Forest Regressor** and provides predictions through an interactive Streamlit web application.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit

## Machine Learning Algorithm
Random Forest Regression

## Input Features
- Age
- Study Time
- Number of Past Failures
- Absences
- First Period Grade (G1)
- Second Period Grade (G2)

## Target Variable
- Final Grade (G3)

## Model Performance

| Metric | Result |
|---|---:|
| MAE | 1.04 |
| MSE | 3.00 |
| RMSE | 1.73 |
| R² Score | 0.8537 |

## Project Structure

```text
Student-Performance-Prediction/
├── app.py
├── student_performance_model.pkl
├── requirements.txt
├── README.md
└── screenshots/
```

## How to Run the Project

1. Clone the repository:
   `git clone YOUR_GITHUB_REPOSITORY_URL`

2. Open the project folder.

3. Install dependencies:
   `pip install -r requirements.txt`

4. Run the application:
   `streamlit run app.py`

5. Open the local URL displayed in your terminal.

## Features
- Student academic performance prediction
- Random Forest Regression model
- Interactive Streamlit interface
- Prediction history
- Downloadable prediction history as CSV
- Model performance metrics

## Disclaimer
Predictions are estimates based on the trained dataset and should not be treated as guaranteed academic outcomes.

## Author
Add your name and GitHub profile link here.
