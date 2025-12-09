from typing import Final


def print_first_ten_multiples_for(n: int) -> None:
    """Print the first 10 multiples of n using a for-loop."""
    for i in range(1, 11):
        print(f"{n} x {i:>2} = {n * i}")


def print_first_ten_multiples_while(n: int) -> None:
    """Print the first 10 multiples of n using a while-loop (controlled iteration)."""
    i = 1
    while i <= 10:
        print(f"{n} x {i:>2} = {n * i}")
        i += 1


def _read_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Please enter a valid integer.")


def main() -> None:
    TITLE: Final[str] = "Loop Task: First 10 Multiples"
    print(TITLE)
    print("=" * len(TITLE))

    n = _read_int("Enter an integer: ")

    print("\nUsing for-loop:")
    print_first_ten_multiples_for(n)

    print("\nUsing while-loop:")
    print_first_ten_multiples_while(n)

    # Another controlled looping variant (bounded range with step),
    # shown as a single expression producing the same 10 multiples:
    multiples = [n * i for i in range(1, 11, 1)]  # explicit step for clarity
    print("\nAs a list (comprehension with controlled step):")
    print(multiples)


if __name__ == "__main__":
    main()


