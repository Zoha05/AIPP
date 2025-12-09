from typing import Iterable, Union, List

Number = Union[int, float]

def sum_of_squares(numbers: Iterable[Number]) -> Number:
    """Return the sum of squares of the given numbers."""
    total: Number = 0
    for x in numbers:
        total += x * x
    return total


def parse_numbers(text: str) -> List[float]:
    """Parse a string containing numbers separated by spaces or commas into a list of floats.

    Raises ValueError if any token is not a valid number.
    """
    # Allow both commas and spaces as separators
    tokens = [t for part in text.split(',') for t in part.split()]
    numbers: List[float] = []
    for tok in tokens:
        if tok == '':
            continue
        numbers.append(float(tok))
    return numbers


def main():
    print("Sum of Squares Calculator")
    print("Enter numbers separated by spaces or commas. Type 'quit' to exit.")
    while True:
        user = input("\nEnter numbers: ").strip()
        if user.lower() in ('quit', 'exit'):
            print("Goodbye!")
            break
        if not user:
            print("No input provided. Please enter one or more numbers.")
            continue
        try:
            nums = parse_numbers(user)
        except ValueError:
            print("Invalid input: please enter only numeric values separated by spaces or commas.")
            continue
        result = sum_of_squares(nums)
        # Print a friendly result with two decimal places for floats
        print(f"Numbers: {nums}")
        print(f"Sum of squares: {result:.2f}")


if __name__ == "__main__":
    main()
