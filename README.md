# Model Deployment and Serving

## Overview

This project demonstrates how to deploy a trained machine learning model as a REST API using Flask.

A Random Forest classifier is trained on the Iris dataset and serialized using Joblib. The Flask application loads the serialized model when the application starts and exposes a POST endpoint for real-time predictions.

## Project Objectives

- Train a machine learning model.
- Serialize the trained model using Joblib.
- Create a Flask REST API.
- Load the model during application startup.
- Accept JSON prediction requests.
- Return prediction results and class probabilities.
- Handle invalid requests gracefully.
- Test the API using curl.
- Document the deployment process.

## Project Structure

```text
Model-Deployment-and-Serving/
├── README.md
├── requirements.txt
├── .gitignore
├── app/
│   ├── main.py
│   ├── train_model.py
│   └── model.joblib
├── tests/
│   └── test_api.sh
└── docs/
    └── api_test_log.txt
Machine Learning Model

The project uses the Iris dataset available through scikit-learn.

The model is:

Random Forest Classifier
100 estimators
Random state: 42

The trained model is serialized using Joblib.

Setup

Clone the repository:

git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Model-Deployment-and-Serving

Create a virtual environment:

python3 -m venv venv
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt
Generate the Model

If the serialized model needs to be regenerated:

python app/train_model.py

This creates:

app/model.joblib
Start the API

Run:

python app/main.py

The API will be available at:

http://127.0.0.1:5000
API Endpoint
GET /

Checks whether the API is running.

Example:

curl http://127.0.0.1:5000/
POST /predict

Accepts four Iris flower measurements.

Request:

{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}

Example:

curl -X POST http://127.0.0.1:5000/predict \
-H "Content-Type: application/json" \
-d '{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}'

Example response:

{
  "class": "setosa",
  "prediction": 0,
  "probabilities": {
    "setosa": 1.0,
    "versicolor": 0.0,
    "virginica": 0.0
  }
}
Error Handling

The API validates the request payload and reports missing or invalid values.

For example, if required features are missing, the API returns HTTP 400 with an error message.

Testing

The API can be tested using:

./tests/test_api.sh

The test output is saved in:

docs/api_test_log.txt
Deployment Considerations

Important considerations for production model serving include:

API latency
Model loading time
Input validation
Error handling
Logging
Security
Scalability
Resource utilization
Model versioning
Monitoring
Dependency management

The Flask development server is used for this educational project. A production deployment should use a production WSGI server and appropriate infrastructure.

## Technologies Used
Python
Flask
scikit-learn
Joblib
REST API
JSON
curl
Git and GitHub
