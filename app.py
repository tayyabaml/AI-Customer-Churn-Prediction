from flask import Flask, render_template, request
import pandas as pd
import pickle

app = Flask(__name__)

# Load model and encoders
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("encoders.pkl", "rb") as f:
    encoders = pickle.load(f)


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = ""

    if request.method == "POST":

        data = {
            "Gender": request.form["Gender"],
            "Senior Citizen": request.form["Senior Citizen"],
            "Partner": request.form["Partner"],
            "Dependents": request.form["Dependents"],
            "Tenure Months": int(request.form["Tenure Months"]),
            "Phone Service": request.form["Phone Service"],
            "Multiple Lines": request.form["Multiple Lines"],
            "Internet Service": request.form["Internet Service"],
            "Online Security": request.form["Online Security"],
            "Online Backup": request.form["Online Backup"],
            "Device Protection": request.form["Device Protection"],
            "Tech Support": request.form["Tech Support"],
            "Streaming TV": request.form["Streaming TV"],
            "Streaming Movies": request.form["Streaming Movies"],
            "Contract": request.form["Contract"],
            "Paperless Billing": request.form["Paperless Billing"],
            "Payment Method": request.form["Payment Method"],
            "Monthly Charges": float(request.form["Monthly Charges"]),
            "Total Charges": float(request.form["Total Charges"]),
            "CLTV": int(request.form["CLTV"])
        }

        input_df = pd.DataFrame([data])

        # Encode only categorical columns
        for col in encoders:
            input_df[col] = encoders[col].transform(input_df[col].astype(str))

        pred = model.predict(input_df)[0]

        if pred == 1:
            prediction = "⚠️ Customer Will Churn"
        else:
            prediction = "✅ Customer Will Not Churn"

    return render_template("index.html", prediction=prediction)


if __name__ == "__main__":
    app.run(debug=True)