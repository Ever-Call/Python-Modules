#!/usr/bin/env python3

import sys
import typing


def main() -> None:
    files = sys.argv
    if len(files) != 2:
        print(f"Usage: {files[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    file = sys.argv[1]
    error_address = file
    try:
        print(f"Accessing file '{file}'")
        f: typing.TextIO = open(file, "r")
        print("---\n")
        text = f.read()
        print(text)
        print("---")
        f.close()
        print(f"File '{file}' closed.\n")
        lines = text.splitlines()
        transformed_lines = [line + "#" for line in lines]
        transformed_text = "\n".join(transformed_lines) + "\n"
        print("Transform data:")
        print("---\n")
        print(transformed_text)
        print("---")
        address = input("Enter new file name (or empty): ")
        error_address = address
        if not address:
            print("Not saving data.")
            return
        print(f"Saving data to '{address}'")
        save_file: typing.TextIO = open(address, "w")
        save_file.write(transformed_text)
        save_file.close()
        print(f"Data saved in file '{address}'.")
    except FileNotFoundError as e:
        print(f"Error opening file '{error_address}':", e)
    except PermissionError as e:
        print(f"Error opening file '{error_address}':", e)
    except IsADirectoryError as e:
        print(f"Error opening file '{error_address}':", e)


if __name__ == "__main__":
    main()
