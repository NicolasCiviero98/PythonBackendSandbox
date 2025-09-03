import json
import uuid
from datetime import datetime

def default_encoder(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    if isinstance(obj, uuid.UUID):
        return str(obj)
    if isinstance(obj, set):
        return list(obj)
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")

def dumps(obj, **kwargs) -> str:
    return json.dumps(obj, default=default_encoder, separators=(",", ":"), **kwargs)

def loads(s: str):
    return json.loads(s)
