from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) 

@app.route('/api/contact', methods=['POST'])
def handle_contact():
    data = request.json
    
    name = data.get('name')
    email = data.get('email')
    subject = data.get('subject')
    message = data.get('message')

    print(f"New message from: {name} ({email})")
    print(f"Subject: {subject}")
    print(f"Message: {message}")
    print("-" * 30)

    return jsonify({
        "status": "success", 
        "message": "Cảm ơn bạn! Lời nhắn của bạn đã được gửi thành công."
    }), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)