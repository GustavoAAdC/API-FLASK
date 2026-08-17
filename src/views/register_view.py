from flask_restful import Resource
from flask import request, jsonify, make_response
from marshmallow import ValidationError
from src.schemas.register_schema import registro_schema, registros_schema
from src.services import register_service 
from src import api 

class RegistroList(Resource):
    def get(self):
        registros = registro_service.listar_registro()

        if not registros:
            return make_response(jsonify({"message": "Nenhum registro encontrado!"}), 404) 

        return make_response(jsonify(registros_schema.dump(registros)), 200)

    def post(self):
        try:
            registro = registro_schema.load(request.get_json())
            resultado = register.cadastrar_registro(registro)
            return make_response(jsonify(registro_schema.dump(resultado)), 201)

        except ValidationError as err:
            return make_response(jsonify({"message": str(err)}), 400)


api.add_resource(RegistroList, '/registros')

class RegistroResource(Resource):
    def get(self, id_registro):
        
        registro.register_service.listar_registro_id(id_registro)

        if not registro:
            return make_response(jsonify({"message": "Registro não encontrado!"}), 404)
        
        return make_response(jsonify(registro_schema.dump(registro)), 200)


api.add.resource(RegistroResource, '/registros/<int:id_registro>')