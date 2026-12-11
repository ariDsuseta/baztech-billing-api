import tomllib
from pathlib import Path

from pydantic import BaseModel

# Mengarah ke root (baztech_biling_api/pyproject.toml)
BASE_PATH = Path(__file__).resolve().parents[3]
PYPROJECT_PATH = BASE_PATH / "pyproject.toml"


class AppConfig(BaseModel):
    title: str
    version: str
    description: str
    summary: str = "Management Pelanggan & Tagihan Internet"
    api_prefix: str = "/api/v1"
    environment: str = "development"


def load_app_config() -> AppConfig:
    with PYPROJECT_PATH.open("rb") as f:
        data = tomllib.load(f)

    project = data.get("project", {})

    return AppConfig(
        title=project.get("name", "Baztech Billing API").replace("-", " ").title(),
        version=project.get("version", "0.1.0"),
        description=project.get(
            "description",
            "Sistem API untuk pengelolaan data pelanggan dan tagihan bulanan internet.",
        ),
    )


app_config = load_app_config()
