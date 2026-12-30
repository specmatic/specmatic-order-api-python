from flask import Blueprint, Response, abort, jsonify, request

from api import database
from api.models import Id
from api.products.models import Product

products = Blueprint("products", __name__, url_prefix="/products")


@products.route("/", methods=["GET"])
def get_products():
    p_type = Product.validate_args(request.args.get("type"))
    return Product.dump(database.search_products(p_type))


@products.route("/", methods=["POST"])
def add_product():
    product: Product = Product.new_product(request.json)
    product = database.add_product(product)
    return jsonify(id=product.id)


@products.route("<id>", methods=["GET"])
def get_product(id: str):  # noqa: A002
    params: Id = Id.load(id)
    product = database.get_product_by_id_or_404(params.id)
    return Product.dump(product)


@products.route("<id>", methods=["POST"])
def update_product(id: str):  # noqa: A002
    params: Id = Id.load(id)
    product = database.get_product_by_id_or_404(params.id)
    new_data: Product = Product.load(request.json)
    database.update_product(product, new_data)
    return Response("success", 200, mimetype="text/plain")


@products.route("<id>", methods=["DELETE"])
def delete_product(id: str):  # noqa: A002F
    params: Id = Id.load(id)
    product = database.get_product_by_id_or_404(params.id)
    database.delete_product(product)
    return Response("success", 200, mimetype="text/plain")


@products.route("<id>/image", methods=["PUT"])
def update_product_image(id: str):  # noqa: A002
    if request.mimetype != "multipart/form-data":
        abort(415, "Unsupported media type")
    new_image = Product.validate_image(request.files.get("image"))
    params: Id = Id.load(id)
    product = database.get_product_by_id_or_404(params.id)
    database.update_product_image(product, new_image)
    return jsonify(message="Product image updated successfully", productId=params.id)
