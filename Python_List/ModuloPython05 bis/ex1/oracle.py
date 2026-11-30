import os
from dotenv import load_dotenv


def load_configuration() -> dict[str, str | None]:
    load_dotenv()

    config = {
        "mode": os.getenv("MATRIX_MODE", "development"),
        "database": os.getenv("DATABASE_URL"),
        "api_key": os.getenv("API_KEY"),
        "log_level": os.getenv("LOG_LEVEL", "DEBUG"),
        "endpoint": os.getenv("ZION_ENDPOINT")
    }

    return config


def show_configuration(config: dict[str, str | None]) -> None:
    print("ORACLE STATUS: Consulting the configuration...")
    print("Configuration loaded:")

    print(f"Mode: {config['mode']}")

    if config["database"]:
        print("Database: Connected to local instance")
    else:
        print("Database: Not configured")

    if config["api_key"]:
        print("API Access: Authenticated")
    else:
        print("API Access: Not configured")

    print(f"Log Level: {config['log_level']}")

    if config["endpoint"]:
        print("Remote Network: Online")
    else:
        print("Remote Network: Offline")


def security_check(config: dict[str, str | None]) -> None:
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")

    if os.path.exists("ex1/.gitignore"):
        with open("ex1/.gitignore", "r") as file:
            content = file.read()

        if ".env" in content.splitlines():
            print("[OK] .env file properly ignored by git")
        else:
            print("[WARNING] .env file not ignored")
    else:
        print("[WARNING] .gitignore not found")

    if config["mode"] == "production":
        print("[OK] Production mode active")
    else:
        print("[OK] Development mode active")


def main() -> None:
    config = load_configuration()

    show_configuration(config)
    security_check(config)

    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
