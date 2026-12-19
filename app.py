from flask import Flask, render_template, request, jsonify
import joblib

from feature_extraction import extract_features

app = Flask(__name__)

# Load trained model
saved_data = joblib.load(
    "models/phishing_model.pkl"
)

model = saved_data["model"]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json()

        if not data:
            return jsonify({
                "error": "Please enter a URL."
            }), 400

        url = data.get("url", "").strip()

        if not url:
            return jsonify({
                "error": "URL cannot be empty."
            }), 400

        features = extract_features(url)

        prediction = model.predict([features])[0]

        if prediction == 0:

            result = "Phishing"

            message = (
                "Warning! This URL has been classified "
                "as potentially phishing."
            )

        else:

            result = "Legitimate"

            message = (
                "This URL has been classified as legitimate "
                "by our machine learning model."
            )

        return jsonify({

            "prediction": result,

            "message": message

        })

    except ValueError as error:

        return jsonify({
            "error": str(error)
        }), 400

    except Exception:

        return jsonify({
            "error": "Something went wrong. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)