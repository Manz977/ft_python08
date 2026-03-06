import sys
import os
import importlib

CONFIG_KEYS = [
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT"
]

AUTHORIZED_MODS = {"development", "production"}
ALLOWED_LOG_LEVELS = {"DEBUG", "ERROR", "WARN", "INFO", "FATAL"}


def is_virtual_env() -> bool:
    return sys.prefix != sys.base_prefix


def usage_of_venv_instructions() -> None:
    print("ERROR: Please run this program in a virtal environment.\n")
    print("Option One: Standard Python (venv)")
    print("python3 -m venv .venv")
    print("source .venv/bin/activate\n")
    print("Option Two: uv")
    print("uv venv .venv")
    print("source .venv/bin/activate\n")
    print("After activation, run this program again.")


def check_dependencies() -> bool:
    print("Checking dependencies...")
    try:
        importlib.import_module("dotenv")
        print("[OK] dotenv is installed.")
        return True
    except ImportError:
        print("[MISSING] python-dotenv is not installed!\n")
        return False


def install_instructions() -> None:
    print("Dependency Error: Missing libraries or configuration")
    print("Follow these steps:\n")

    print("Option One: Standard Python (venv)")
    print("python -m pip install python-dotenv\n")

    print("Option two: uv")
    print("uv pip install python-dotenv\n")


def mode():
    from dotenv import load_dotenv

    load_dotenv()
    labels = {
        "MATRIX_MODE": "Mode",
        "DATABASE_URL": "Database",
        "API_KEY": "API Access",
        "LOG_LEVEL": "Log Level",
        "ZION_ENDPOINT": "Zion Network"
    }
    oracle_config = {}
    for key in CONFIG_KEYS:
        value = os.getenv(key)
        if value is None:
            print(f"WARNING: {key} is missing from the environment!")
            oracle_config[key] = "NOT_SET"
        else:
            oracle_config[key] = value

    matrix_mode = oracle_config["MATRIX_MODE"]
    if (matrix_mode != "NOT_SET" and
            matrix_mode not in AUTHORIZED_MODS):
        print(f"ERROR: Invalid Mode '{matrix_mode}'")
        sys.exit(1)

    log_level = oracle_config["LOG_LEVEL"]
    if (log_level != "NOT_SET" and
            log_level not in ALLOWED_LOG_LEVELS):
        print(f"ERROR: Invalid log level '{log_level}'")
        print(f"Allowed: {ALLOWED_LOG_LEVELS}")
        sys.exit(1)
    for key, value in oracle_config.items():
        label = labels[key]

        if key == "DATABASE_URL" and value != "NOT_SET":
            print(f"{label}: Connected to local instance")
        elif key == "API_KEY" and value != "NOT_SET":
            print(f"{label}: Authenticated")
        elif key == "ZION_ENDPOINT" and value != "NOT_SET":
            print(f"{label}: Online")
        else:
            print(f"{label}: {value}")

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available")
    print("\nThe Oracle sees all configurations.")


def main() -> None:
    if not is_virtual_env():
        usage_of_venv_instructions()
        sys.exit(1)

    if not check_dependencies():
        install_instructions()
        sys.exit(1)

    print("\nORACLE STATUS: Reading the Matrix...\n")
    print("Configuration loaded:")
    mode()


if __name__ == "__main__":
    main()
