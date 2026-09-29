#!/usr/bin/env python3

def secure_archive(file: str, action: str = "r",
                   content: str = "") -> tuple[bool, str]:
    try:
        if action == "r":
            with open(file, action) as f:
                return (True, f.read())
        elif action == "w":
            with open(file, action) as f:
                f.write(content)
                return (True, "Content successfully written to file")
        else:
            return (False, f"Invalid action {action}")
    # except FileNotFoundError as e:
    #     return (False, str(e))
    # except PermissionError as e:
    #     return (False, str(e))
    # except IsADirectoryError as e:
    #     return (False, str(e))
    except OSError as e:
        return (False, str(e))


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    # print(secure_archive("/etc/master.passwd"))
    print(secure_archive("../ex2/amogus"))
    print()
    print("Using 'secure_archive' to read from a regular file:")
    print(secure_archive("../ex1/text.txt"))
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("./example", "w", "susss"))
