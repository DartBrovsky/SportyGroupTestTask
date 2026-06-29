import json
from functools import lru_cache
from pathlib import Path
from typing import Any

SCHEMAS_DIR = Path(__file__).parent / "schemas"


@lru_cache
def load_json_schema(schema_name: str) -> dict[str, Any]:
    filename = schema_name if schema_name.endswith(".json") else f"{schema_name}.json"
    schema_path = SCHEMAS_DIR / filename

    if not schema_path.is_file():
        raise FileNotFoundError(f"JSON schema was not found: {schema_path}")

    return json.loads(schema_path.read_text(encoding="utf-8"))
