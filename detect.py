import joblib

# Load your trained AI model
model = joblib.load("spam_detector.pkl")

while True:
    message = input("Enter a message: ")

    if message.lower() == "exit":
        break

    prediction = model.predict([message])[0]

    if prediction == 1:
        print("WARNING: Potential spam!")
    else:
        print("No spam detected.")