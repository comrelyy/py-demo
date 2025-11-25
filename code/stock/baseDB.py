import sqlite3
from flask import g
from pathlib import Path
from bootstrap import app

# DATABASE = Path.absolute(Path(__file__).parent / 'stock.db')

# def connect_db():
#     conn = sqlite3.connect(DATABASE)
#     conn.row_factory = sqlite3.Row
#     return conn

# def get_db():
#     db = getattr(g, 'db', None)
#     if db is None:
#         db = g.db = connect_db()
#     return db

# @app.before_request
# def before_request():
#     g.db = connect_db()

# @app.teardown_request
# def teardown_request(exception):
#     db = getattr(g, 'db', None)
#     if db is not None:
#         db.close()

