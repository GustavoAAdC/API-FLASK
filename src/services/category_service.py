from ..models.category_model import CategoriaModel
from connection import db

# 1. Cadastrar Categoria
def cadastrar_categoria(categoria):
    # Geralmente a categoria só precisa do campo "nome"
    categoria_db = CategoriaModel(nome=categoria.nome)
    
    db.session.add(categoria_db)
    db.session.commit()
    return categoria_db

# 2. Listar todas as categorias
def listar_categorias():
    return CategoriaModel.query.all()

# 3. Listar categoria por ID
def listar_categoria_id(id):
    return CategoriaModel.query.get(id)

# 4. Editar Categoria
def editar_categoria(id, nova_categoria):
    categoria = CategoriaModel.query.get(id)
    
    if categoria:
        categoria.nome = nova_categoria['nome']
        
        db.session.commit()
        return categoria
        
    return None

# 5. Deletar Categoria
def deletar_categoria(id):
    categoria = CategoriaModel.query.get(id)
    
    if categoria:
        db.session.delete(categoria)
        db.session.commit()
        return True
        
    return False