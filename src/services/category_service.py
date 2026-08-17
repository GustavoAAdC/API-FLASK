from ..models.category_model import CategoriaModel
from ..models.product_model import ProdutoModel # IMPORTANTE: Para checar se a categoria está em uso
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
        # CORREÇÃO: Trocado ['nome'] por .nome porque 'nova_categoria' é um objeto!
        categoria.nome = nova_categoria.nome
        
        db.session.commit()
        return categoria
        
    return None

# 5. Deletar Categoria
def deletar_categoria(id):
    categoria = CategoriaModel.query.get(id)
    
    if categoria:
        # REGRA DE PROTEÇÃO: Procura se existe ALGUM produto usando esta categoria
        produto_em_uso = ProdutoModel.query.filter_by(fk_categoria_id=id).first()
        
        if produto_em_uso:
            # Se achou algum produto, lança o erro para a View avisar o usuário!
            raise ValueError("Não é possível deletar esta categoria pois existem produtos vinculados a ela.")
        
        db.session.delete(categoria)
        db.session.commit()
        return True
        
    return False