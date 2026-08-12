import os
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

db = SQLAlchemy()

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv('URL_DATABASE')
    SQLALCHEMY_TRACK_MODIFICATIONS = False