def count_vowels(text):
    """Return the number of vowels in text."""
    vowels = "aeiou"
    return sum(character.lower() in vowels for character in text)


def count_consonants(text):
    """Return the number of consonants in text."""
    vowels = "aeiou"
    return sum(
        character.isalpha()
        and character.lower() not in vowels
        for character in text
    )


def main():
    text = input("Enter a string: ")
    print(f"Vowels: {count_vowels(text)}")
    print(f"Consonants: {count_consonants(text)}")


if __name__ == "__main__":
    main()