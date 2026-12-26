import os
from datetime import datetime, timezone
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from the first free server of Zhang. Managed with Muse."

@app.route('/health')
def health():
    return jsonify(status='ok', time=datetime.now(timezone.utc).isoformat())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 10000)))
