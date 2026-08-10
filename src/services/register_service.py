from ..models.register_model import RegistroModel
from ..models.product_model import ProdutoModel
from connection import db

def cadastrar_registro(registro):
    produto = ProdutoModel.query.get(registro.fk_produto_id)

    if not produto:
        raise ValueError('Produto não encontrado!')

    if register.tipo == 1:
        produto.qtd_estoque += registro.quantidade

    elif register.tipo == 0:
        if produto.qtd_estoque < registro.quantidade:
            raise ValueError('Estoque insuficiente! Saldo Atual: {produto.qtd_estoque}')

            produto.qtd_estoque =- registro.quantidade

    registro_db = RegistroModel(tipo=registro.tipo, quantidade=registro.quantidade, fk_produto_id=registro.fk_produto_id)

    db.session.add(registro_db)
    db.session.commit()

    return registro_db

def listar.registros():
    return RegistroModel.query.all()

def listar_produto_id(id):
    return RegistroModel.query.get(id)

def deletar_registro(id):
    return RegistroModel.query.filter_by(fk_produto_id=produto_id).all()