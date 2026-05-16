import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = "secret-key"
    DATABASE = os.path.join(BASE_DIR, "instance", "database.db")
    DEBUG = True