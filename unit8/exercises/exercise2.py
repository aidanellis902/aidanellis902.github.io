def main():
    digits = input("Enter a series of single-digit numbers: ")

    if not digits or not digits.isdigit():
        print("Please enter only single-digit numbers.")
        return

    total = sum(int(digit) for digit in digits)
    print(f"The sum is {total}.")


if __name__ == "__main__":
    main()