import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")


@dataclass(frozen=True)
class Settings:
    rpc_url: str
    contract_address: str
    start_block: int | None
    end_block: int | None
    lookback_blocks: int
    chunk_size: int
    db_path: Path
    reference_csv: Path


def _opt_int(name: str) -> int | None:
    value = os.getenv(name, "").strip()
    return int(value) if value else None


def _path(name: str, default: str) -> Path:
    p = Path(os.getenv(name, default))
    return p if p.is_absolute() else ROOT / p


def load_settings() -> Settings:
    rpc = os.getenv("RPC_URL", "").strip()
    if not rpc:
        raise ValueError("RPC_URL is not set. Copy .env.example to .env and fill it in.")
    return Settings(
        rpc_url=rpc,
        contract_address=os.getenv("SETTLEMENT_CONTRACT", "").strip(),
        start_block=_opt_int("START_BLOCK"),
        end_block=_opt_int("END_BLOCK"),
        lookback_blocks=int(os.getenv("LOOKBACK_BLOCKS", "2000")),
        chunk_size=int(os.getenv("CHUNK_SIZE", "500")),
        db_path=_path("DB_PATH", "data/warehouse.duckdb"),
        reference_csv=_path("REFERENCE_CSV", "data/reference/daily_reference.csv"),
    )
