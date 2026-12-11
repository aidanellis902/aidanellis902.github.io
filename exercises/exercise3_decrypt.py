from exercise3 import CODES


REVERSE_CODES = {code: letter for letter, code in CODES.items()}


def decrypt_file(encrypted_path):
    with open(encrypted_path, "r", encoding="utf-8") as encrypted_file:
        contents = encrypted_file.read()

    return "".join(REVERSE_CODES.get(character, character) for character in contents)


def main():
    encrypted_path = input("Enter the name of the encrypted file: ").strip()
    print(decrypt_file(encrypted_path))


if __name__ == "__main__":
    main()
