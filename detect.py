import joblib

model = joblib.load("spam_detector.pkl")

while True:
    message = input("\nEnter a message: ")

    if message.lower() == "exit":
        break

    probabilities = model.predict_proba([message])[0]

    spam_index = list(model.classes_).index(1)
    spam_score = probabilities[spam_index] * 100

    print(f"Spam score: {spam_score:.2f}%")

    if spam_score >= 85:
        print("WARNING: High spam risk!")

    elif spam_score >= 60:
        print("Suspicious: More context needed.")

    else:
        print("No strong spam indicators detected.")