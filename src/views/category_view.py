from flask_restful import Resource
from flask import request, jsonify, make_response
from marshmallow import ValidationError

# Importamos a instância do Flask-RESTful (ajuste de acordo com onde sua 'api' é criada)
from src import api 

# Importamos os schemas e services que acabamos de validar
from src.schemas.category_schema import categoria_schema, categorias_schema
from src.services import category_service

# ==========================================
# 1. Rota de Coleção (Várias Categorias)
# ==========================================
class CategoriaList(Resource):
    
    # Rascunho: "Se pedirem para listar tudo, vou na cozinha buscar. Se não tiver, aviso."
    def get(self):
        categorias = category_service.listar_categorias()
        
        if not categorias:
            return make_response(jsonify({"message": "Nenhuma categoria encontrada!"}), 404)
            
        # Pega a lista crua de categorias, passa no "molde" (many=True) e transforma em JSON
        return make_response(jsonify(categorias_schema.dump(categorias)), 200)

    # Rascunho: "Se mandarem dados novos, valido, peço pra cozinha salvar e devolvo a confirmação."
    def post(self):
        try:
            # Pega o JSON da internet e tenta transformar num Objeto Categoria
            categoria_dados = categoria_schema.load(request.get_json())
            
            # Pede para o service salvar no banco
            nova_categoria = category_service.cadastrar_categoria(categoria_dados)
            
            # Devolve 201 (Created) e os dados da categoria recém-criada
            return make_response(jsonify(categoria_schema.dump(nova_categoria)), 201)
            
        except ValidationError as err:
            # Se o usuário não mandou o "nome" ou mandou menos de 3 letras, cai aqui!
            return make_response(jsonify(err.messages), 400)


# ==========================================
# 2. Rota de Item Único (Uma Categoria por ID)
# ==========================================
class CategoriaResource(Resource):
    
    def get(self, id_categoria):
        categoria = category_service.listar_categoria_id(id_categoria)
        
        if not categoria:
            return make_response(jsonify({"message": "Categoria não encontrada!"}), 404)
            
        return make_response(jsonify(categoria_schema.dump(categoria)), 200)

    def put(self, id_categoria):
        try:
            # Pega as alterações enviadas pelo usuário
            novos_dados = categoria_schema.load(request.get_json())
            
            # Manda a cozinha editar
            categoria_editada = category_service.editar_categoria(id_categoria, novos_dados)
            
            if not categoria_editada:
                return make_response(jsonify({"message": "Categoria não encontrada!"}), 404)
                
            return make_response(jsonify(categoria_schema.dump(categoria_editada)), 200)
            
        except ValidationError as err:
            # Captura erros de formatação do nome
            return make_response(jsonify(err.messages), 400)

    def delete(self, id_categoria):
        try:
            # Tenta deletar a categoria
            deletou = category_service.deletar_categoria(id_categoria)
            
            if deletou:
                return make_response(jsonify({"message": "Categoria deletada com sucesso!"}), 200)
                
            return make_response(jsonify({"message": "Categoria não encontrada!"}), 404)
            
        except ValueError as err:
            # Lembra daquela Regra de Proteção que colocamos no Service?
            # Se a categoria tiver produtos e o Service lançar um erro, o código pula direto pra cá!
            return make_response(jsonify({"message": str(err)}), 400)


# ==========================================
# 3. Registrando as Rotas na API
# ==========================================
api.add_resource(CategoriaList, '/categorias')
api.add_resource(CategoriaResource, '/categorias/<int:id_categoria>')