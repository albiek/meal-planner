import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

os.environ.setdefault("MEAL_PLANNER_DATA_DIR", "/tmp/meal-planner-test-data")

from app import create_app
from app.config import TestConfig


@pytest.fixture
def app(tmp_path):
    os.environ["MEAL_PLANNER_DATA_DIR"] = str(tmp_path)
    config = TestConfig
    config.DATABASE_URL = f"sqlite:///{tmp_path / 'test.db'}"
    app = create_app(config)
    app.config.update(TESTING=True)
    yield app


@pytest.fixture
def client(app):
    return app.test_client()
