from connection import db

class ProdutoModel(db.Model):
    __tablename__ = 'produtos'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(120), nullable=False)
    uni_medida = db.Column(db.String(120), nullable=False)
    qtd_estoque = db.Column(db.Integer, nullable=False, default=0)
    vlr_unitario = db.Column(db.Numeric(10,2), nullable=False)

    
    fk_categoria_id = db.Column(db.Integer, db.ForeignKey("categorias.id"), nullable=False)

   
    categoria = db.relationship("CategoriaModel", back_populates='produtos')
    registros = db.relationship("RegistroModel", back_populates='produto')

    
    
    
    
