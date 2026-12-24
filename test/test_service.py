import json
import pathlib
from urllib.request import urlopen

import pytest
from testcontainers.core.container import DockerContainer
from testcontainers.core.wait_strategies import HttpWaitStrategy

PROJECT = pathlib.Path(__file__).parent.parent
START = "pip install --quiet -r requirements.txt && flask run --host 0.0.0.0"


@pytest.fixture(scope="module")
def service_url():
    """Run the service from a clean Python image, as it is deployed."""
    container = (
        DockerContainer("python:3.12-slim")
        .with_volume_mapping(str(PROJECT), "/app", "ro")
        .with_kwargs(working_dir="/app")
        .with_command(["sh", "-c", START])
        .with_exposed_ports(5000)
        .waiting_for(HttpWaitStrategy(5000, "/products").with_startup_timeout(180))
    )
    with container:
        yield f"http://{container.get_container_host_ip()}:{container.get_exposed_port(5000)}"


def test_lists_products(service_url):
    with urlopen(f"{service_url}/products") as response:
        products = json.load(response)
    assert [product["name"] for product in products] == ["XYZ Phone", "Gemini"]
