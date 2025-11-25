from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import unittest

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///stock.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
if __name__ == '__main__':
    with app.test.request_context():
        app.preprocess_request()
    #app.run(port=8071,debug=True)