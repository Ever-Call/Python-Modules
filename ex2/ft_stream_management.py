#!/usr/bin/env python3

import sys
import typing

# o flush() é usado um sys.stdout pois o sys.stdin é executado antes que buffer
# do stdout imprima, então precisamos forçar que buffer seja descarregado no
# stdout para que apareça o texto


def transform_text(text: str) -> None:
    lines = text.splitlines()
    transformed_lines = [line + "#" for line in lines]
    transformed_text = "\n".join(transformed_lines) + "\n"
    print("Transform data:")
    print("---\n")
    print(transformed_text)
    print("---")
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    file = sys.stdin.readline().rstrip("\n")
    if not file:
        print("Not saving data.")
        return
    print(f"Saving data to '{file}'")
    try:
        save_file: typing.IO = open(file, "w")
        save_file.write(transformed_text)
        save_file.close()
        print(f"Data saved in file '{file}'.")
    except FileNotFoundError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file}': {e}\n")
        print("Data not saved.")
    except PermissionError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file}': {e}\n")
        print("Data not saved.")
    except IsADirectoryError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file}': {e}\n")
        print("Data not saved.")


def main() -> None:
    files = sys.argv
    if len(files) != 2:
        print(f"Usage: {files[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    file = sys.argv[1]
    try:
        print(f"Accessing file '{file}'")
        f: typing.IO = open(file, "r")
        print("---\n")
        text = f.read()
        print(text)
        print("---")
        f.close()
        print(f"File '{file}' closed.\n")
        transform_text(text)
    except FileNotFoundError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file}': {e}\n")
    except PermissionError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file}': {e}\n")
    except IsADirectoryError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file}': {e}\n")


if __name__ == "__main__":
    main()
