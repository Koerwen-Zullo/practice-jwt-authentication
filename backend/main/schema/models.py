from ..import database

class User(database.Model):
    id = database.Column(database.Integer, primary_key=True)
    username = database.Column(database.String(80), unique=True, nullable=False)
    password = database.Column(database.String(80), unique=False, nullable=False)
    email = database.Column(database.String(80), unique=True, nullable=False)

