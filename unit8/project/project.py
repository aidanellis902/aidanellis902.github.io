from collections import Counter


def to_pig_latin(word: str) -> str:
    """Convert one word to Pig Latin."""
    if not word:
        return word
    suffix = "AY" if word.isupper() else "ay"
    return word[1:] + word[0] + suffix


def convert_sentence(sentence: str) -> str:
    """Convert every word in a sentence to Pig Latin."""
    return " ".join(to_pig_latin(word) for word in sentence.split())


def most_frequent_character(text: str) -> str | None:
    """Return the first most-frequent character in text."""
    if not text:
        return None

    counts = Counter(text)
    return max(counts, key=counts.get)


def main() -> None:
    sentence = input("Enter a sentence: ")
    print("Pig Latin:", convert_sentence(sentence))

    character = most_frequent_character(sentence)
    if character is not None:
        print("Most frequent character:", repr(character))


if __name__ == "__main__":
    main()