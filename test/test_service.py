import json
from urllib.request import urlopen


def test_lists_products(service_url):
    with urlopen(f"{service_url}/products") as response:
        products = json.load(response)
    assert [product["name"] for product in products] == ["XYZ Phone", "Gemini"]
