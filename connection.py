import os
from dotenv import load_dotenv 
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow

load_dotenv()

db =  SQLAlchemy()
ma = Marshmallow()

class Config:
    SQLALCHEMY_DATABASE_URI=os.getenv('URL_DATABASE')

    # desabilitar o rastreamento de modificação dos objetos
    SQLALCHEMY_TRACK_MODIFICATIONS = False 