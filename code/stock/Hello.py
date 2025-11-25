from bootstrap import app
from flask import request
@app.route('/hello/<name>')
def hello(name):
    return f"Hello, {name}!"

@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        return "This is a POST request to the login page."
    else:
        return "This is the login page."

# app.add_url_rule('/hello', 'hello', hello)
