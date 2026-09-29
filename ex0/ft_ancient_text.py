#!/usr/bin/env python3

import sys
import typing

if __name__ == "__main__":
    files = sys.argv
    if len(files) != 2:
        print(f"Usage: {files[0]} <file>")
    else:
        print("=== Cyber Archives Recovery ===")
        file = sys.argv[1]
        try:
            print(f"Accessing file '{file}'")
            f: typing.IO = open(file, "r")
            print("---\n")
            print(f.read())
            print("---")
            f.close()
            print(f"File '{file}' closed.")
        except FileNotFoundError as e:
            print(f"Error opening file '{file}':", e)
        except PermissionError as e:
            print(f"Error opening file '{file}':", e)
        except IsADirectoryError as e:
            print(f"Error opening file '{file}':", e)

# importamos typing apenas para usar o typing.IO
# open() retorna um objeto do arquivo que vai ser aberto e nele contem o fd
