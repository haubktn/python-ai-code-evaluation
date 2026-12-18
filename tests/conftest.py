import importlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

IMPLEMENTATIONS = {
    "reference": "revenue.reference",
    "model": "revenue.model_response",
}


def pytest_addoption(parser):
    parser.addoption(
        "--impl",
        default="reference",
        choices=sorted(IMPLEMENTATIONS),
        help="Which implementation to test: 'reference' (default) or 'model' (the simulated AI answer).",
    )


@pytest.fixture
def monthly_net_revenue(request):
    name = request.config.getoption("--impl")
    return importlib.import_module(IMPLEMENTATIONS[name]).monthly_net_revenue
