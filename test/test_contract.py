import os
import pathlib
import threading

from testcontainers.core.container import DockerContainer

PROJECT = pathlib.Path(__file__).parent.parent
WORKDIR = "/usr/src/app"
TIMEOUT_SECONDS = 600


def test_conforms_to_contract(service):
    """Run the Specmatic suite in specmatic.yaml against the service."""
    # Create these first, so Docker doesn't create them as root on Linux.
    reports = PROJECT / "build" / "reports" / "specmatic"
    reports.mkdir(parents=True, exist_ok=True)
    license_dir = pathlib.Path.home() / ".specmatic"
    license_dir.mkdir(exist_ok=True)

    specmatic = (
        DockerContainer("specmatic/enterprise")
        .with_command("run-suite --agent")
        .with_volume_mapping(str(PROJECT), WORKDIR, "ro")
        .with_volume_mapping(str(reports), f"{WORKDIR}/build/reports/specmatic", "rw")
        .with_volume_mapping(str(license_dir), "/root/.specmatic", "ro")
        .with_env("PROVIDER_URL", f"http://host.docker.internal:{service.get_exposed_port(5000)}")
        .with_kwargs(working_dir=WORKDIR, extra_hosts={"host.docker.internal": "host-gateway"})
    )
    if license_content := os.environ.get("SPECMATIC_LICENSE_CONTENT"):
        specmatic.with_env("SPECMATIC_LICENSE_CONTENT", license_content)

    timed_out = threading.Event()

    def stop_on_timeout():
        timed_out.set()
        container.kill()

    with specmatic:
        container = specmatic.get_wrapped_container()
        timer = threading.Timer(TIMEOUT_SECONDS, stop_on_timeout)
        timer.start()
        try:
            for chunk in container.logs(stream=True, follow=True):
                print(chunk.decode(errors="replace"), end="", flush=True)  # noqa: T201
            exit_code = container.wait()["StatusCode"]
        finally:
            timer.cancel()

    assert not timed_out.is_set(), f"Specmatic didn't finish within {TIMEOUT_SECONDS} seconds"
    assert exit_code == 0, f"Specmatic exited with {exit_code}; see {reports}"
