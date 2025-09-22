from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from src.modules.catalog.application.use_cases.create_product_use_case import (
    CreateProductUseCase,
)
from src.modules.catalog.application.use_cases.get_product_use_case import (
    GetProductUseCase,
)
from src.modules.catalog.application.use_cases.list_products_use_case import (
    ListProductsUseCase,
)
from src.modules.catalog.application.use_cases.delete_product_use_case import (
    DeleteProductUseCase,
)
from src.modules.catalog.adapters.inbound.rest.schemas.product_schema import (
    product_create_schema,
    product_response_schema,
    products_response_schema,
)
from src.modules.catalog.application.dtos.product_dto import ProductRequestDto
from src.modules.catalog.domain.exceptions import (
    ProductNotFoundError,
    ProductDomainError,
)


class ProductController:

    def __init__(
        self,
        create_product_use_case: CreateProductUseCase,
        get_product_use_case: GetProductUseCase,
        list_products_use_case: ListProductsUseCase,
        delete_product_use_case: DeleteProductUseCase,
    ):
        self.create_product_use_case = create_product_use_case
        self.get_product_use_case = get_product_use_case
        self.list_products_use_case = list_products_use_case
        self.delete_product_use_case = delete_product_use_case

        self.blueprint = Blueprint("products", __name__, url_prefix="/api/products")
        self._register_routes()

    def _register_routes(self) -> None:
        self.blueprint.add_url_rule(
            "",
            "create_product",
            self.create_product,
            methods=["POST"],
        )
        self.blueprint.add_url_rule(
            "",
            "list_products",
            self.list_products,
            methods=["GET"],
        )
        self.blueprint.add_url_rule(
            "/<string:product_id>",
            "get_product",
            self.get_product,
            methods=["GET"],
        )
        self.blueprint.add_url_rule(
            "/<string:product_id>",
            "delete_product",
            self.delete_product,
            methods=["DELETE"],
        )

    def create_product(self) -> tuple:
        try:
            json_data = request.get_json()
            if not json_data:
                return jsonify({"error": "No input data provided"}), 400

            data = product_create_schema.load(json_data)
            product = self.create_product_use_case.execute(ProductRequestDto(**data))  # type: ignore
            return (jsonify(product_response_schema.dump(product)), 201)
        except (ProductDomainError, ValidationError) as e:
            return jsonify({"error": str(e)}), 400

    def get_product(self, product_id: str) -> tuple:
        try:
            product = self.get_product_use_case.execute(product_id)
            return jsonify(product_response_schema.dump(product)), 200
        except ProductDomainError as e:
            return jsonify({"error": str(e)}), 400
        except ProductNotFoundError as e:
            return jsonify({"error": str(e)}), 404

    def list_products(self) -> tuple:
        try:
            category = request.args.get("category")
            limit = int(request.args.get("limit", 100))
            offset = int(request.args.get("offset", 0))

            products = self.list_products_use_case.execute(
                category=category, limit=limit, offset=offset
            )

            return (
                jsonify(
                    {
                        "products": products_response_schema.dump(products),
                        "total": len(products),
                        "limit": limit,
                        "offset": offset,
                    }
                ),
                200,
            )

        except ProductDomainError as e:
            return jsonify({"error": str(e)}), 400

    def delete_product(self, product_id: str) -> tuple:
        try:
            _ = self.delete_product_use_case.execute(product_id)
            return jsonify({"message": "Product deleted successfully"}), 200

        except ProductDomainError as e:
            return jsonify({"error": str(e)}), 400
        except ProductNotFoundError as e:
            return jsonify({"error": str(e)}), 404
