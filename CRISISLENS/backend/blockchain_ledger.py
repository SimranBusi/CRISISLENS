import json
import hashlib
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock

LEDGER_PATH = Path(__file__).resolve().parent / "blockchain.json"
_LOCK = Lock()


def _utc_now():
    return datetime.now(timezone.utc).isoformat()


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _hash_block(block_without_hash):
    return hashlib.sha256(_canonical(block_without_hash).encode("utf-8")).hexdigest()


def _load():
    if not LEDGER_PATH.exists():
        return {"chain": [], "network": "CRISISLENS-LOCAL-TAMPER-EVIDENT-LEDGER", "version": 1}
    try:
        data = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("chain"), list):
            raise ValueError("Invalid ledger format")
        return data
    except Exception:
        return {"chain": [], "network": "CRISISLENS-LOCAL-TAMPER-EVIDENT-LEDGER", "version": 1}


def append_event(event_type, entity_type, entity_id=None, data=None):
    with _LOCK:
        ledger = _load()
        chain = ledger["chain"]
        index = len(chain)
        previous_hash = chain[-1]["hash"] if chain else "0" * 64
        block = {
            "index": index,
            "timestamp": _utc_now(),
            "event_type": str(event_type),
            "entity_type": str(entity_type),
            "entity_id": entity_id,
            "data": data or {},
            "previous_hash": previous_hash,
        }
        block["hash"] = _hash_block(block)
        chain.append(block)
        ledger["last_hash"] = block["hash"]
        ledger["updated_at"] = block["timestamp"]
        LEDGER_PATH.write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")
        return block


def verify_chain():
    ledger = _load()
    chain = ledger.get("chain", [])
    previous_hash = "0" * 64
    errors = []
    for expected_index, block in enumerate(chain):
        if block.get("index") != expected_index:
            errors.append(f"Index mismatch at block {expected_index}")
        if block.get("previous_hash") != previous_hash:
            errors.append(f"Previous hash mismatch at block {expected_index}")
        body = {k: block[k] for k in ("index", "timestamp", "event_type", "entity_type", "entity_id", "data", "previous_hash")}
        expected_hash = _hash_block(body)
        if block.get("hash") != expected_hash:
            errors.append(f"Hash mismatch at block {expected_index}")
        previous_hash = block.get("hash", "")
    return {"valid": not errors, "block_count": len(chain), "errors": errors, "last_hash": previous_hash}


def get_ledger():
    return _load()
