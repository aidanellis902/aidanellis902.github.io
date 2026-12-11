def display_if_prime(number):
    """Display number if it is prime."""
    for divisor in range(2, number):
        if number % divisor == 0:
            return

    print(number)


def main():
    while True:
        try:
            limit = int(input("Enter an integer greater than 1: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if limit > 1:
            break

        print("The number must be greater than 1.")

    numbers = list(range(2, limit + 1))

    for number in numbers:
        display_if_prime(number)


if __name__ == "__main__":
    main()