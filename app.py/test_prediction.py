from app import model_data, predict_forest

student = [18, 2, 0, 6, 5, 6]

prediction = predict_forest(model_data, student)

print("Student Performance Prediction")
print("------------------------------")
print("Predicted G3:", round(prediction, 2))