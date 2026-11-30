from pathlib import Path
import csv
import json
import logging
from typing import Any, List, Dict, Optional

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


class PersistentDataStore:


    @staticmethod
    def save_json(file_path: str | Path, data: dict | list) -> bool:

        path = Path(file_path) if file_path else None
        if not path:
            logging.error("JSON Save failed: Invalid or empty path provided.")
            return False

        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(data, indent=4), encoding="utf-8")
            return True
        except (PermissionError, IOError) as e:
            logging.error(f"Failed to save JSON to '{path}'. System error: {e}")
            return False

    @staticmethod
    def load_json(file_path: str | Path, default_factory: Optional[Any] = None) -> Any:

        if default_factory is None:
            default_factory = {}

        path = Path(file_path) if file_path else None
        if not path:
            logging.warning("No JSON path targeted. Falling back to baseline configuration.")
            return default_factory

        if not path.exists():
            logging.warning(f"File asset not located at '{path}'. Constructing fresh framework profiles.")
            PersistentDataStore.save_json(path, default_factory)
            return default_factory

        if not path.is_file():
            logging.error(f"Target system location represents a folder structural path: '{path}'")
            return default_factory

        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as error_context:
            logging.error(
                f"Data corruption identified at '{path}' ({type(error_context).__name__}). Resolving with fallback matrix.")
            return default_factory
        except PermissionError:
            logging.error(f"System access level restrictions encountered while reading: '{path}'")
            return default_factory

    @staticmethod
    def save_csv(file_path: str | Path, data: List[Dict[str, Any]], headers: List[str]) -> bool:

        path = Path(file_path) if file_path else None
        if not path:
            logging.error("CSV Save failed: Invalid or empty path provided.")
            return False

        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open(mode="w", encoding="utf-8", newline="") as csv_file:
                writer = csv.DictWriter(csv_file, fieldnames=headers)
                writer.writeheader()
                writer.writerows(data)
            return True
        except (PermissionError, IOError) as e:
            logging.error(f"Failed to write CSV file state at '{path}'. Error details: {e}")
            return False

    @staticmethod
    def load_csv(file_path: str | Path, headers: List[str]) -> List[Dict[str, Any]]:

        path = Path(file_path) if file_path else None
        if not path:
            logging.warning("No CSV path provided. Rejecting ingestion.")
            return []

        if not path.exists():
            logging.warning(f"CSV ledger not found at '{path}'. Registering structured baseline indices.")
            PersistentDataStore.save_csv(path, [], headers)
            return []

        if not path.is_file():
            logging.error(f"Specified destination path reflects non-file entity parameters: '{path}'")
            return []

        try:
            with path.open(mode="r", encoding="utf-8", newline="") as csv_file:
                reader = csv.DictReader(csv_file)
                if reader.fieldnames and not all(header in reader.fieldnames for header in headers):
                    logging.warning(f"CSV headers in '{path}' mismatch expected layout. Data may be malformed.")
                return list(reader)
        except (UnicodeDecodeError, csv.Error) as execution_anomaly:
            logging.error(
                f"Failed parsing corrupted CSV spreadsheet matrices at '{path}' ({type(execution_anomaly).__name__}).")
            return []
        except PermissionError:
            logging.error(f"File permissions security token exception on file read operations: '{path}'")
            return []


if __name__ == "__main__":
    storage_root = Path("./data_warehouse_cluster")
    user_registry = storage_root / "profiles" / "user_nodes.json"
    audit_ledger = storage_root / "metrics" / "activity_logs.csv"

    csv_schema = ["index_id", "timestamp", "payload_signature"]
    mock_dataset = [
        {"index_id": "1001", "timestamp": "2026-09-29 23:55:00", "payload_signature": "INIT_SUCCESS"},
        {"index_id": "1002", "timestamp": "2026-09-29 23:56:12", "payload_signature": "SYNC_COMPLETE"}
    ]

    print("=== Step 1: Active Execution Over Empty File Architecture ===")
    user_profiles = PersistentDataStore.load_json(user_registry,
                                                  default_factory={"active_sessions": [], "status": "ONLINE"})
    event_history = PersistentDataStore.load_csv(audit_ledger, headers=csv_schema)

    print(f"Loaded JSON State: {user_profiles}")
    print(f"Loaded CSV Matrix Rows: {len(event_history)}")

    print("\n=== Step 2: Injecting and Retransmitting Datasets ===")
    PersistentDataStore.save_csv(audit_ledger, data=mock_dataset, headers=csv_schema)
    updated_history = PersistentDataStore.load_csv(audit_ledger, headers=csv_schema)
    print(f"Successfully committed and retrieved CSV rows: {len(updated_history)}")

    print("\n=== Step 3: Simulating Severe In-Transit Hardware Corruption ===")
    user_registry.write_text("{ unclosed_json_bracket: true, 'invalid_quote_pairing': ", encoding="utf-8")
    audit_ledger.write_text("\x00\x00\xff\xfe--fatal-binary-corruption-error-sequence--", encoding="utf-8")

    recovered_json = PersistentDataStore.load_json(user_registry,
                                                   default_factory={"active_sessions": [], "status": "ONLINE"})
    recovered_csv = PersistentDataStore.load_csv(audit_ledger, headers=csv_schema)

    print(f"Post-Corruption JSON Recovered State: {recovered_json}")
    print(f"Post-Corruption CSV Recovered Matrix Rows: {len(recovered_csv)}")

    print("\n=== Step 4: Storage Infrastructure Garbage Collection ===")
    user_registry.unlink(missing_ok=True)
    audit_ledger.unlink(missing_ok=True)
    user_registry.parent.rmdir()
    audit_ledger.parent.rmdir()
    storage_root.rmdir()
    print("Filesystem pipeline environments cleanly recycled.")
