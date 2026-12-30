import pathlib

import pytest
from testcontainers.core.container import DockerContainer
from testcontainers.core.wait_strategies import HttpWaitStrategy

PROJECT = pathlib.Path(__file__).parent.parent
START = "pip install --quiet -r requirements.txt && flask run --host 0.0.0.0"


@pytest.fixture(scope="module")
def service():
    """Run the service from a clean Python image, as it is deployed. Each test module gets fresh data."""
    container = (
        DockerContainer("python:3.12-slim")
        .with_volume_mapping(str(PROJECT), "/app", "ro")
        # The project is mounted read-only, so give uploaded images somewhere to go.
        .with_tmpfs_mount("/app/api/static/uploads")
        .with_kwargs(working_dir="/app")
        .with_command(["sh", "-c", START])
        .with_exposed_ports(5000)
        .waiting_for(HttpWaitStrategy(5000, "/products").with_startup_timeout(180))
    )
    with container:
        yield container


@pytest.fixture(scope="module")
def service_url(service):
    return f"http://{service.get_container_host_ip()}:{service.get_exposed_port(5000)}"
