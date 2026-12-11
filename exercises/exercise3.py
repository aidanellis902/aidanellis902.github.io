import string


# Private-use Unicode characters keep the codes distinct from ordinary text.
CODES = {
    letter: chr(0xE000 + index)
    for index, letter in enumerate(string.ascii_uppercase + string.ascii_lowercase)
}


def encrypt_file(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as input_file:
        contents = input_file.read()

    with open(output_path, "w", encoding="utf-8") as output_file:
        for character in contents:
            output_file.write(CODES.get(character, character))


def main():
    input_path = input("Enter the name of the file to encrypt: ").strip()
    output_path = input("Enter the name of the encrypted file: ").strip()
    encrypt_file(input_path, output_path)
    print(f"Encrypted file written to {output_path}.")


if __name__ == "__main__":
    main()