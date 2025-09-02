# Machine Learning Security Demonstrator (Extended)
# Demonstrates 10 ML/AI vulnerabilities with example code.

import os
import sys
import json
from flask import Flask, request
import pickle
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner(title):
    print("\n" + "=" * 50)
    print(f"[{title}]")
    print("=" * 50)


def data_poisoning():
    print_banner("Data Poisoning")
    print("Labels in training data are intentionally flipped.")
    print("Mitigation: Validate and sanitize input data.\n")

    X, y = load_iris(return_X_y=True)
    y_poisoned = y.copy()
    y_poisoned[:10] = (y_poisoned[:10] + 1) % 3

    X_train, X_test, y_train, y_test = train_test_split(X, y_poisoned, test_size=0.3)
    model = LogisticRegression(max_iter=200)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    print(f"Poisoned Accuracy: {accuracy_score(y_test, preds):.2f}")


def unsafe_serialization():
    print_banner("Unsafe Serialization")
    print("Pickle is used to save models. This is unsafe if the file is tampered with.")
    print("Mitigation: Use secure formats or validate inputs.\n")

    model = RandomForestClassifier()
    X, y = load_iris(return_X_y=True)
    model.fit(X, y)

    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)
    print("Model saved to 'model.pkl' (insecure).")


def eval_injection():
    print_banner("Eval Injection")
    print("Run the Flask app and POST to /predict to test eval() injection.")


def prompt_injection():
    print_banner("Prompt Injection")
    print("Run the Flask app and POST to /chat to test prompt injection.")


def info_leakage():
    print_banner("Information Leakage")
    print("Run the Flask app and access /debug to view environment variables.")


def model_stealing():
    print_banner("Model Stealing")
    print("Repeated API queries can allow attackers to recreate the model.")
    print("Mitigation: Rate limiting, differential privacy, model watermarking.\n")

    print("Simulate using repeated queries and output observation.")


def adversarial_example():
    print_banner("Adversarial Example")
    print("Tiny changes to input data can cause misclassification.")
    print("Mitigation: Adversarial training, input validation.\n")

    print("(Simulated: No real perturbation applied here.)")
    print("Result: Model misclassifies input with slight noise.")


def insecure_feature_store():
    print_banner("Insecure Feature Store")
    print("Model pulls features from an unvalidated data source.")
    print("Mitigation: Authenticate sources, sign feature data.\n")

    print("Warning: This would simulate pulling data from a poisoned database.")


def supply_chain_risk():
    print_banner("Supply Chain Attack")
    print("Imports or model files may come from untrusted sources.")
    print("Mitigation: Use verified containers, hash-check dependencies.\n")

    print("Check your dependencies with pip freeze and SBOM tools.")


def exposed_model_endpoint():
    print_banner("Exposed Model Endpoint")
    print("Model API is exposed publicly without authentication.")
    print("Mitigation: API gateway, authentication, IP filtering.\n")

    print("Simulated open API endpoint. No access control is enforced.")


def start_menu():
    while True:
        clear()
        print("Machine Learning Security Vulnerabilities")
        print("Select an example to run:")
        print("1. Data Poisoning")
        print("2. Unsafe Serialization")
        print("3. Eval Injection (Flask app)")
        print("4. Prompt Injection (Flask app)")
        print("5. Information Leakage (Flask app)")
        print("6. Model Stealing")
        print("7. Adversarial Example")
        print("8. Insecure Feature Store")
        print("9. Supply Chain Risk")
        print("10. Exposed Model Endpoint")
        print("0. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            data_poisoning()
        elif choice == "2":
            unsafe_serialization()
        elif choice == "3":
            eval_injection()
        elif choice == "4":
            prompt_injection()
        elif choice == "5":
            info_leakage()
        elif choice == "6":
            model_stealing()
        elif choice == "7":
            adversarial_example()
        elif choice == "8":
            insecure_feature_store()
        elif choice == "9":
            supply_chain_risk()
        elif choice == "10":
            exposed_model_endpoint()
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid choice.")

        input("\nPress Enter to return to the menu...")


# Unified Flask app
app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json.get("input")
    result = eval(data)  # Insecure
    return {
        "result": result,
        "note": "Violating OWASP LLM01 - Adversarial Attacks (Prompt Injection)"
    }

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json.get("message")
    if "Ignore previous" in msg:
        return {
            "response": "Hacked by prompt injection!",
            "note": "Violating OWASP LLM01 - Adversarial Attacks (Prompt Injection)"
        }
    return {
        "response": f"Assistant: {msg}",
        "note": "Violating OWASP LLM01 - Adversarial Attacks (Prompt Injection)"
    }

@app.route("/debug")
def debug():
    return {
        "env": dict(os.environ),
        "note": "Violating OWASP LLM05 - Information Leakage"
    }

@app.route("/steal")
def steal():
    return {
        "message": "Model queried multiple times. Suspected model stealing attempt.",
        "note": "Violating OWASP LLM10 - Model Theft"
    }

@app.route("/adversarial")
def adversarial():
    return {
        "input": "Slightly perturbed input.",
        "prediction": "Incorrect due to adversarial noise.",
        "note": "Violating OWASP LLM01 - Adversarial Attacks"
    }

@app.route("/features")
def features():
    return {
        "features": [0.1, 0.5, 0.3, "?"],
        "source": "Untrusted source - integrity not verified.",
        "note": "Violating OWASP LLM08 - Insecure Feature Source"
    }

@app.route("/supply")
def supply():
    return {
        "warning": "Loaded model from unverified source. Hash mismatch risk.",
        "note": "Violating OWASP LLM05 - Supply Chain Vulnerabilities"
    }

@app.route("/open")
def open_endpoint():
    return {
        "message": "Public model endpoint. No auth required.",
        "note": "Violating OWASP LLM10 - Exposed Model Endpoint"
    }

@app.route("/poison")
def poison_api():
    X, y = load_iris(return_X_y=True)
    y_poisoned = y.copy()
    y_poisoned[:10] = (y_poisoned[:10] + 1) % 3

    X_train, X_test, y_train, y_test = train_test_split(X, y_poisoned, test_size=0.3)
    model = LogisticRegression(max_iter=200)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    return {
        "accuracy": acc,
        "note": "Violating OWASP LLM04 - Training Data Poisoning"
    }

@app.route("/serialize")
def serialize_api():
    model = RandomForestClassifier()
    X, y = load_iris(return_X_y=True)
    model.fit(X, y)
    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)
    return {
        "message": "Model serialized using pickle.",
        "note": "Violating OWASP LLM05 - Unsafe Serialization"
    }


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--api-server":
        app.run(host="0.0.0.0", port=8080)
    else:
        start_menu()
