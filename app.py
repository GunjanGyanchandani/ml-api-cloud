from flask import Flask, request, jsonify
import joblib

application = Flask(__name__)

# Load dummy model
# model = joblib.load('sentiment_model.joblib')

@application.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    text = data.get('text', '')
    # Dummy prediction
    prediction = 'positive' if 'fantastic' in text.lower() else 'neutral'
    return jsonify({
        'input_text': text,
        'sentiment_prediction': prediction
    })

if __name__ == '__main__':
    application.run(port=5000)
