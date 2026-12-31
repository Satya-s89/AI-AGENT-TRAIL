import joblib
import re

model = joblib.load("spam_detector.pkl")

def analyze_message(message):

    text = message.lower()

    probabilities = model.predict_proba([message])[0]
    spam_index = list(model.classes_).index(1)
    spam_score = probabilities[spam_index] * 100

    reasons = []

    # Detect requests to share sensitive credentials
    if re.search(
        r"(share|send|provide|tell)\s+(me\s+)?"
        r"(your\s+)?(otp|pin|password|cvv)\b",
        text
    ):
        reasons.append(
            "Possible request for sensitive credentials"
        )

    # Detect suspicious job payment requests
    if "job" in text and any(
        word in text for word in [
            "registration fee",
            "security deposit",
            "joining fee"
        ]
    ):
        reasons.append("Suspicious job payment request")

    # Detect lottery scams
    if "lottery" in text and "claim" in text:
        reasons.append("Possible lottery scam")

    print(f"\nML spam score: {spam_score:.2f}%")

    if reasons:
        print("WARNING: Potential security threat!")

        for reason in reasons:
            print("-", reason)

    elif spam_score >= 85:
        print("WARNING: High spam risk!")

    elif spam_score >= 60:
        print("Suspicious: More context needed.")

    else:
        print("No strong indicators detected.")

while True:

    message = input("\nEnter a message: ")

    if message.lower() == "exit":
        break

    analyze_message(message)