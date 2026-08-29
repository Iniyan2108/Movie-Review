from flask import Flask, render_template, request, jsonify
import pickle
import pandas as pd
import os

app = Flask(__name__)

# Load the model
MODEL_PATH = os.path.join(os.getcwd(), 'models', 'movie_model.pkl')
with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        # Extract features
        budget = float(data.get('Budget'))
        imdb = float(data.get('IMDb_Rating'))
        screens = int(data.get('Screens'))
        
        # Create DataFrame for prediction
        input_data = pd.DataFrame([[budget, imdb, screens]], 
                                 columns=['Budget', 'IMDb_Rating', 'Screens'])
        
        # Predict
        prediction = model.predict(input_data)[0]
        result = "Hit" if prediction == 1 else "Flop"
        
        return jsonify({
            'success': True,
            'prediction': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True, port=5001)
