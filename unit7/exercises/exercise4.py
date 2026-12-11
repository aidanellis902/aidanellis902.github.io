def main():
    numbers = []

    for count in range(1, 21):
        number = float(input(f"Enter number {count}: "))
        numbers.append(number)

    print(f"\nLowest number: {min(numbers)}")
    print(f"Highest number: {max(numbers)}")
    print(f"Total: {sum(numbers)}")
    print(f"Average: {sum(numbers) / len(numbers)}")


if __name__ == "__main__":
    main()