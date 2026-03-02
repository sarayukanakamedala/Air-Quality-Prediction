from flask import Flask, request, render_template
import pickle

app = Flask(__name__)

# load trained model
model = pickle.load(open('tree_gridcv.pkl', 'rb'))


@app.route('/')
def home():
    return render_template("home.html")


@app.route('/predict', methods=['POST'])
def predict():

    # ---- Model Prediction (using all 8 inputs) ----
    AQI_predict = model.predict([[
        request.form["T"],
        request.form["TM"],
        request.form["Tm"],
        request.form["SLP"],
        request.form["H"],
        request.form["VV"],
        request.form["V"],
        request.form["VM"]
    ]])

    AQI_value = float(AQI_predict[0])

    # ---- Rule-based status (stable & demo-friendly) ----
    # Using main environmental factors
    T = float(request.form["T"])
    H = float(request.form["H"])
    VV = float(request.form["VV"])

    if VV >= 5 and H < 55 and T < 30:
        status = "Good 😄"
        color = "green"
        message = "Air quality is good and safe."

    elif VV >= 3 and H < 70:
        status = "Moderate 🙂"
        color = "orange"
        message = "Air quality is acceptable."

    elif VV >= 1:
        status = "Poor 😷"
        color = "red"
        message = "Air quality is poor. Take precautions."

    else:
        status = "Unsafe ⚠️"
        color = "darkred"
        message = "Air quality is unsafe. Stay indoors if possible."

    # ---- Send results to result page ----
    return render_template(
        "result.html",
        prediction=round(AQI_value, 2),
        status=status,
        message=message,
        color=color
    )


if __name__ == "__main__":
    app.run(debug=True)