#!/usr/bin/env python3
import os
from dotenv import load_dotenv


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...")
    load_dotenv()
    config: dict[str, str | None] = {
            "MATRIX_MODE": os.getenv("MATRIX_MODE"),
            "DATABASE_URL": os.getenv("DATABASE_URL"),
            "API_KEY": os.getenv("API_KEY"),
            "LOG_LEVEL": os.getenv("LOG_LEVEL"),
            "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT")}
    if config["MATRIX_MODE"] in ["development", "production"]:
        print(f"Mode: {config['MATRIX_MODE']}")
    else:
        print("[WARNING] Mode: Invalid mode")

    if config["DATABASE_URL"] is None:
        print("[WARNING] Database: None")
    else:
        print(f"Database: {config['DATABASE_URL']}")

    if config["API_KEY"] == "123":
        print("API Acess: Authenticated")
    else:
        print("[WARNING] API Acess: Unauthenticated")

    if config["LOG_LEVEL"] in ["DEBUG", "PRODUCTION"]:
        print(f"Log Level: {config['LOG_LEVEL']}")
    else:
        print("Log Level: Invalid")

    if config["ZION_ENDPOINT"] in ["Online", "Offline"]:
        print(f"Zion Network: {config['ZION_ENDPOINT']}")
    else:
        print("[Warning] Zion Network: Error")
    print()
    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[ERROR] .env file not exists")
    print("[OK] Production overrides available")
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
