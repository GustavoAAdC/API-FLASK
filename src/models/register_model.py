from connection import db
from datetime import datetime

class RegistroModel(db.Model):
    __tablename__ = 'registros'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    dth_registro = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    tipo = db.Column(db.Integer, nullable=False) 
    quantidade = db.Column(db.Integer, nullable=False)

    
    fk_produto_id = db.Column(db.Integer, db.ForeignKey("produtos.id"), nullable=False)

    
    produto = db.relationship("ProdutoModel", back_populates='registros')