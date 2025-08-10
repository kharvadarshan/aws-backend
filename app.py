from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import pymongo
from business import get_data  # Make sure this exists

# Load environment variables
load_dotenv()

# Initialize app
app = Flask(__name__)
CORS(app,resources={r"/*": {"origins": "http://3.110.190.148:3000"}})

# MongoDB setup
MONGO_URI = os.getenv('MONGO_URI')
client = pymongo.MongoClient(MONGO_URI)
db = client.mydb
users = db['users']

# Example API to get data from another function
@app.route('/api', methods=['GET'])
def api():
    data = get_data()
    return jsonify({'data': data})

# Form submission endpoint
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')

    if not name or not email or not message:
        return jsonify({'error': 'All fields are required'}), 400

    data = {'name': name, 'email': email, 'message': message}
    print("Received form data:", data)

    users.insert_one(data)
    return jsonify({"message": "User added successfully"}), 201

# Run server
if __name__ == "__main__":
    app.run(port=5004, host='0.0.0.0', debug=True)
