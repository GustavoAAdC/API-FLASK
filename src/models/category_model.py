from connection import db

class CategoriaModel(db.Model):
    __tablename__ = 'categorias'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    descricao = db.Column(db.String(120), nullable=False)

    
    produtos = db.relationship("ProdutoModel", back_populates='categoria', cascade='all, delete')