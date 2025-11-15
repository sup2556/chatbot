from flask import Flask, request, jsonify, render_template
import pandas as pd

app = Flask(__name__)

# Load training data
data = pd.read_csv('training_data.csv')

# Convert dataset into a list of (input, response)
training_pairs = list(zip(data['input'], data['response']))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_response', methods=['POST'])
def get_response():
    user_input = request.json.get('message', '').strip().lower()

    best_response = None

    # 🔍 Keyword/partial match logic
    for pattern, reply in training_pairs:
        pattern = pattern.lower()

        # If user input CONTAINS the pattern → match
        if pattern in user_input:
            best_response = reply
            break

        # If pattern contains user input → also match
        if user_input in pattern and len(user_input) > 2:
            best_response = reply
            break

    # Default fallback if no match found
    if not best_response:
        best_response = "I'm here for you. Can you tell me more about what you're feeling?"

    return jsonify({'response': best_response})

if __name__ == "__main__":
    app.run(debug=True)
