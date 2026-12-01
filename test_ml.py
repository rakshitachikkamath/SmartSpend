
from modules.ml_models import (
    predict_next_month,
    detect_anomalies,
    evaluate_prediction_model
)

# Monthly expense prediction
print("MONTHLY EXPENSE PREDICTION")

prediction, message = predict_next_month()

if message:
    print(message)
else:
    print("Predicted next month expense: ₹", prediction)


# Unusual expense detection
print("\nUNUSUAL EXPENSE DETECTION")

unusual, message = detect_anomalies()

if message:
    print(message)
elif unusual.empty:
    print("No unusual transactions identified.")
else:
    print(unusual[
        ["id", "title", "category", "amount"]
    ])
mae, message = evaluate_prediction_model()

if message:
    print(message)
else:
    print("MODEL EVALUATION")
    print("Mean Absolute Error:", mae)
    print("Average prediction error: ₹", mae)