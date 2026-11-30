from pathlib import Path
import json
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def load_json_data(file_path: str | Path, default_data: dict = None) -> dict:
    if default_data is None:
        default_data = {}

    path = Path(file_path) if file_path else None


    if not path:
        logging.warning("No path provided. Returning default data.")
        return default_data

    if not path.exists():
        logging.warning(f"File missing at '{path}'. Attempting to initialize default file.")
        try:

            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(default_data, indent=4), encoding="utf-8")
            return default_data
        except (PermissionError, IOError) as e:
            logging.error(f"Could not create default file due to system restrictions: {e}")
            return default_data


    if not path.is_file():
        logging.error(f"Path target exists but is a directory, not a file: '{path}'")
        return default_data

    try:
        raw_content = path.read_text(encoding="utf-8")
        return json.loads(raw_content)
    except UnicodeDecodeError:
        logging.error(f"File at '{path}' is corrupted or contains invalid character encodings.")
        return default_data
    except json.JSONDecodeError:
        logging.error(f"File at '{path}' contains malformed or corrupted JSON structure.")
        return default_data
    except PermissionError:
        logging.error(f"Read permission denied for file: '{path}'")
        return default_data



if __name__ == "__main__":

    sample_file = Path("./config_sandbox/app_settings.json")
    fallback_template = {"user": "guest", "theme": "dark", "version": 1.0}

    print("--- Running Scenario A: Missing File ---")
    data = load_json_data(sample_file, default_data=fallback_template)
    print(f"Loaded Data: {data}\n")

    print("--- Running Scenario B: Corrupted Data ---")
    sample_file.write_text("{ broken json: true ", encoding="utf-8")  # Intentionally break it
    corrupted_data = load_json_data(sample_file, default_data=fallback_template)
    print(f"Loaded Data (After corruption fallback): {corrupted_data}\n")

    if sample_file.exists():
        sample_file.unlink()
        sample_file.parent.rmdir()

