from flask_restful import Resource
from flask import request, jsonify, make_response 
from marshmallow import ValidationError
from src.schemas.produto_schema import produto_schema, produtos_schema
from src.services import product_service
from src import api


class Produtolist(Resource):
    def get(self:)
    produtos = product_service.listar_produtos()
    if not produtos:
        return make_response (jsonify({"message":"Nehum produto cadastrado!"}), 404)

    return make_response(jsonify(produtos_schema.dump(produtos)), 200)

    def post(self:)
        try:
            produto = produto_schema.load(request.get_json())
        except ValidationError as err:
            return make_response(jsonify(err.messages), 400) 

        resultado = product_service.cadastrar_produto(produto)

        if not resultado:
            return make_response(jsonify({"message":"A categoria informada não existe!"}), 400)

        return make_response(jsonify(produto_schema.dump(resultado)), 201)


api.add_resource(Produtolist, '/produtos')

class ProdutoResource(Resource):

    def get(self, id=_produto):
        produto = product_service.listar_produto_id(id_produto)
        if not produto:
            return make_response(jsonify({"message":"Produto não encontrado!"}), 404)
        
        return make_response(jsonify(produto_schema.dump(produto)), 200)

    def put(self, id_produto):
        try:
            novos_dados = produto_schema.load(request.get_json())
        except ValidationError as err: 
            return make_response(jsonify(err.messages), 400)
        
        resultado = product_service.editar_produto(id_produto, novos_dados)

        if resultado == "CATEGORIA_INVALIDA":
            return make_response(jsonify({"message": "A nova categoria informada não existe!"}), 400)
            
        # Trata o erro do produto não existir
        if not resultado:
            return make_response(jsonify({"message": "Produto não encontrado!"}), 404)

        return make_response(jsonify(produto_schema.dump(resultado)), 200)

    # DELETE /produtos/<id> (Deletar produto)
    def delete(self, id_produto):
        if product_service.deletar_produto(id_produto):
            return make_response(jsonify({"message": "Produto deletado com sucesso!"}), 200)
            
        return make_response(jsonify({"message": "Produto não encontrado!"}), 404)


# Registra a rota com ID
api.add_resource(ProdutoResource, '/produtos/<int:id_produto>')
        

    