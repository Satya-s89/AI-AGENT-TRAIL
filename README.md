# AI-AGENT-TRAIL — Spam & Threat Detector

A lightweight command-line spam and security-threat detector combining a pre-trained `scikit-learn` TF-IDF + Logistic Regression model with rule-based phishing/scam heuristics.

## Project Files

- `detect.py` — Interactive CLI script that scores messages using the ML model and checks for common scam/credential-phishing patterns.
- `spam_detector.pkl` — Pre-trained `scikit-learn` `Pipeline` (`TfidfVectorizer(ngram_range=(1, 2))` + `LogisticRegression(class_weight="balanced", C=1.0, max_iter=1000)`).

## Requirements

- Python 3
- `joblib`
- `scikit-learn` *(note: `spam_detector.pkl` was saved with `scikit-learn` 1.6.1; newer versions such as 1.9.0 will emit an `InconsistentVersionWarning` when loading)*

Install dependencies:

```bash
pip install joblib scikit-learn
```

## Usage

Run the detector from the repository root:

```bash
python detect.py
```

*(On Windows, if `python` opens the Microsoft Store prompt, use `py detect.py`.)*

Enter any message at the prompt to analyze it, or type `exit` to quit.

## How Classification Works

For each message, `analyze_message` computes an `ML spam score` (`0.00%`–`100.00%`) using `model.predict_proba` and runs regex/keyword checks:

1. **Rule-based security threat checks** (triggered if matched, regardless of score):
   - Requests to share, send, provide, or tell an `otp`, `pin`, `password`, or `cvv`.
   - Job-related messages mentioning `registration fee`, `security deposit`, or `joining fee`.
   - Messages containing both `lottery` and `claim`.
2. **ML probability thresholds** (when no rule-based threat is triggered):
   - `>= 85%` — `WARNING: High spam risk!`
   - `>= 60%` — `Suspicious: More context needed.`
   - `< 60%` — `No strong indicators detected.`
