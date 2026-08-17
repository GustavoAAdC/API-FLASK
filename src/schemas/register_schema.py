from connection import ma
from src.models.register_model import RegistroModel
from marshmallow import fields, validate

class RegistroSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = RegistroModel
        load_instance = True
        include_fk = True  # OBRIGATÓRIO: Permite que o Marshmallow leia e valide a chave estrangeira (fk_produto_id)

    # A data/hora só é exibida na resposta (dump_only), nunca exigida na entrada
    dth_registro = fields.DateTime(dump_only=True)

    # Exige que seja estritamente 0 (Saída) ou 1 (Entrada)
    tipo = fields.Integer(
        required=True,
        validate=validate.OneOf(
            [0, 1],
            error='O tipo deve ser 0 para Saída ou 1 para Entrada!'
        )
    )

    # Exige que a movimentação seja de pelo menos 1 item
    quantidade = fields.Integer(
        required=True,
        validate=validate.Range(
            min=1,
            error='A quantidade movimentada deve ser de no mínimo 1 item!'
        )
    )

    # Exige que o registro esteja associado a um produto
    fk_produto_id = fields.Integer(
        required=True,
        error_messages={'required': 'O ID do produto é obrigatório para registrar a movimentação!'}
    )

# Usado para dar 'load' (receber 1 JSON) e 'dump' (enviar 1 Registro)
registro_schema = RegistroSchema()

# Usado apenas para dar 'dump' em listas (enviar vários Registros no GET)
registros_schema = RegistroSchema(many=True)