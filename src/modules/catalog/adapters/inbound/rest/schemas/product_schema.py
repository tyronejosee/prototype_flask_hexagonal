from marshmallow import Schema, fields, validate


class ProductCreateSchema(Schema):
    name = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    description = fields.Str(required=True, validate=validate.Length(min=1))
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    category = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    stock = fields.Int(required=True, validate=validate.Range(min=0))


class ProductUpdateSchema(Schema):
    name = fields.Str(validate=validate.Length(min=1, max=255))
    description = fields.Str(validate=validate.Length(min=1))
    price = fields.Float(validate=validate.Range(min=0.01))
    category = fields.Str(validate=validate.Length(min=1, max=100))
    stock = fields.Int(validate=validate.Range(min=0))


class ProductResponseSchema(Schema):
    id = fields.Str(required=True)
    name = fields.Str(required=True)
    description = fields.Str(required=True)
    price = fields.Float(required=True)
    category = fields.Str(required=True)
    stock = fields.Int(required=True)
    created_at = fields.DateTime(required=True)
    updated_at = fields.DateTime(required=True)


# Instances of the schemas
product_create_schema = ProductCreateSchema()
product_update_schema = ProductUpdateSchema()
product_response_schema = ProductResponseSchema()
products_response_schema = ProductResponseSchema(many=True)
