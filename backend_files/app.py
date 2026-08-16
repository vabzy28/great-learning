from flask import Flask, request, jsonify
import joblib
import pandas as pd
import os

app = Flask(__name__)

# Load the trained model pipeline
model_path = os.path.join(os.path.dirname(__file__), 'superkart_model.joblib')
model = joblib.load(model_path)

@app.route('/')
def home():
    return "SuperKart Sales Prediction API is running!"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data from request
        json_data = request.get_json()
        
        # Convert JSON into a pandas DataFrame
        input_df = pd.DataFrame([json_data])
        
        # Make predictions using the pipeline
        prediction = model.predict(input_df)
        
        # Return the predicted sales total
        return jsonify({
            'status': 'success',
            'predicted_sales_total': float(prediction[0])
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)


    %%writefile backend_files/requirements.txt
flask==3.0.3
joblib==1.4.2
pandas==2.2.2
numpy==2.0.2
scikit-learn==1.6.1
xgboost==2.1.4
