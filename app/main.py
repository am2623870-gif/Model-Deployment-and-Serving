from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

model_data = joblib.load("app/model.joblib")

model = model_data["model"]
target_names = model_data["target_names"]


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Model Deployment API is running",
        "endpoint": "/predict",
        "method": "POST"
    })


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        if data is None:
            return jsonify({
                "error": "Request body must contain JSON"
            }), 400

        required_features = [
            "sepal_length",
            "sepal_width",
            "petal_length",
            "petal_width"
        ]

        missing_features = [
            feature for feature in required_features
            if feature not in data
        ]

        if missing_features:
            return jsonify({
                "error": "Missing required features",
                "missing": missing_features
            }), 400

        features = [[
            float(data["sepal_length"]),
            float(data["sepal_width"]),
            float(data["petal_length"]),
            float(data["petal_width"])
        ]]

        prediction = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]

        return jsonify({
            "prediction": int(prediction),
            "class": target_names[prediction],
            "probabilities": {
                target_names[i]: round(float(probabilities[i]), 4)
                for i in range(len(target_names))
            }
        })

    except (ValueError, TypeError):
        return jsonify({
            "error": "All feature values must be numeric"
        }), 400

    except Exception as error:
        return jsonify({
            "error": str(error)
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )