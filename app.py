import subprocess
from flask import Flask, request

app = Flask(__name__)

# Hardcoded credentials (bad practice)
HARDCODED_PASSWORD = "super_secret_password123"
API_KEY = "sk_live_51HV9qZGQLm3uY2aPkiLQJLhVDabC457y"

@app.route('/execute', methods=['POST'])
def execute_command():
    # Command injection vulnerability
    command = request.form.get('command')
    result = subprocess.run(command, shell=True, capture_output=True)
    return result.stdout.decode()

@app.route('/file', methods=['GET'])
def read_file():
    # Path traversal vulnerability
    filename = request.args.get('filename')
    with open(filename, 'r') as file:
        return file.read()

@app.route('/login', methods=['POST'])
def login():
    password = request.form.get('password')
    if password == HARDCODED_PASSWORD:
        return "Login successful"
    return "Login failed"

if __name__ == '__main__':
    # Debug=True is risky in production
    app.run(debug=True, host='0.0.0.0')
