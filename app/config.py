import os
from dataclasses import dataclass
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


@dataclass
class Settings:
    app_name: str = os.getenv("APP_NAME", "AI Co-worker Engine")
    data_dir: Path = Path(os.getenv("DATA_DIR", BASE_DIR / "data"))
    sqlite_url: str = os.getenv("SQLITE_URL", f"sqlite:///{BASE_DIR / 'ai_coworker.db'}")
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    use_redis: bool = os.getenv("USE_REDIS", "false").lower() == "true"
    top_k_docs: int = int(os.getenv("TOP_K_DOCS", "3"))


settings = Settings()
