#!/bin/bash

BASE_URL="http://127.0.0.1:5000"

echo "======================================"
echo "Model Deployment API Test"
echo "======================================"

echo ""
echo "1. Testing API health..."
curl -s "$BASE_URL/"

echo ""
echo ""
echo "2. Testing prediction endpoint..."
curl -s -X POST "$BASE_URL/predict" \
-H "Content-Type: application/json" \
-d '{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}'

echo ""
echo ""
echo "3. Testing invalid request..."
curl -s -X POST "$BASE_URL/predict" \
-H "Content-Type: application/json" \
-d '{
  "sepal_length": 5.1,
  "sepal_width": 3.5
}'

echo ""
echo ""
echo "======================================"
echo "API testing completed"
echo "======================================"