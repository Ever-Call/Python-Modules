#!/usr/bin/env python3

from importlib.metadata import version, PackageNotFoundError


def verify_package(pack: str, desc: str) -> bool:
    try:
        print(f"[OK] pandas ({version(pack)}) - {desc}")
    except PackageNotFoundError as e:
        print(e)
        return False
    return True


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    packages = [("pandas", "Data manipulation ready"),
                ("numpy", "Numerical computation ready"),
                ("requests", "Network access ready"),
                ("matplotlib", "Visualization ready")]

    for pack, desc in packages:
        if not verify_package(pack, desc):
            print("Please install missing dependencies and try again.")
            return
