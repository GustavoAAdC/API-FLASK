from flask_restful import Resource
from flask import request, jsonify, make_response
from marshmallow import ValidationError
from src.schemas.user_schema import (
    usuario_schema, usuarios_schema
    )
from src.services import user_service 
from src import api 

class UsuarioList(Resource):
    def get(self):
        usuarios = user_service.listar_usuario()

        if not usuarios:
            return make_response(jsonify({"message": "Não existem usuarios!"}), 404)

        return make_response(jsonify(usuarios_schema.dump(usuarios)), 200)

    def post(self):
        try:
            usuario = usuario_schema.load(request.get_json())
        except ValidationError as err: 
            return err.messages, 400

        if user_service.listar_usuario_email(usuario.email):
            return {"message": "Email já cadastrado!"}, 409

        try:
            resultado = user_service.cadastrar_usuario(usuario)
            
            return usuario_schema.dump(resultado), 201

        except Exception as e:
            return{
                "message":str(err)
            }, 400





api.add_resource(UsuarioList, '/usuarios')


class UsuarioResource(Resource):
    def get(self, id_usuario):
        # 1. Pede para o Service buscar o usuário no banco de dados usando o ID
        usuario = user_service.listar_usuario_id(id_usuario)
        
        # 2. Cláusula de Guarda: E se o usuário não existir?
        if not usuario:
            return {"message": "Usuário não encontrado!"}, 404
            
        # 3. Se existir, usa o Schema (dump) para traduzir o Objeto para JSON
        return usuario_schema.dump(usuario), 200

    def put(self, id_usuario):
        try:
            novo_usuario = usuario_schema.load(request.get_json())

        except ValidationError as err:
            return err.messasges, 400
            
        usuario = user_service.editar_usuario(
            id_usuario, {
                "nome":novo_usuario.nome,
                "email":novo_usuario.email,
                "senha":novo_usuario.senha

            }

        )

            if not usuario:
                return{"message": "Usuário não encontrado!"}, 404

            return usuario_schema.dump(usuario), 200


    def delete(self, id_usuario):
        if user_service.deletar_usuario(id_usuario):
            return {
                "message":"Usuário deletado com sucesso!"
            }, 200
        
        return {"message": "Usuário não encontrado!"}, 404

api.add.resource(UsuarioResource, '/usuarios/<int:id_usuario>')