from ..models.product_model import ProdutoModel
from connection import db 

def cadastrar_produto(produto):
    produto_db = ProdutoModel(nome=produto.nome, uni_medida=produto.uni_medida, qtd_estoque=produto.qtd_estoque, vlr_unitario=produto.vlr_unitario, fk_categoria_id=produto.fk_categoria_id)
    db.session.add(produto_db)
    db.session.commit()
    return produto_db 

def listar_produtos():
    return ProdutoModel.query.all()

def listar_produto_id(id):
    produto_encontrado = ProdutoModel.query.get(id)
    return produto_encontrado

def deletar_produto(id):
    produto = ProdutoModel.query.get(id)
    if produto:
        db.session.delete(produto)
        db.session.commit()
        return True
    return False

def editar_produto(id, novo_produto):
    produto = ProdutoModel.query.get(id)
    if produto:
        produto.nome = novo_produto.nome
        produto.uni_medida = novo_produto.uni_medida
        produto.vlr_unitario = novo_produto.vlr_unitario
        produto.fk_categoria_id = novo_produto.fk_categoria_id
        produto.qtd_estoque = novo_produto.qtd_estoque

        db.session.commit()
        return produto
    return None
