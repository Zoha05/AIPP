from typing import Final


def sum_to_n_for(n: int) -> int:
    """Return the sum of the first n non-negative integers using a for-loop."""
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def sum_to_n_while(n: int) -> int:
    """Return the sum of the first n non-negative integers using a while-loop."""
    total = 0
    i = 1
    while i <= n:
        total += i
        i += 1
    return total


def sum_to_n_formula(n: int) -> int:
    """Return the sum using the closed-form formula n*(n+1)//2 (O(1))."""
    return n * (n + 1) // 2


def _read_non_negative_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a valid integer.")
            continue
        if value < 0:
            print("Please enter a non-negative integer (>= 0).")
            continue
        return value


def main() -> None:
    TITLE: Final[str] = "Loop Task: Sum of First n Numbers"
    print(TITLE)
    print("=" * len(TITLE))

    n = _read_non_negative_int("Enter n (non-negative integer): ")

    print("\nUsing for-loop:")
    print(sum_to_n_for(n))

    print("\nUsing while-loop:")
    print(sum_to_n_while(n))

    print("\nUsing formula (O(1)):")
    print(sum_to_n_formula(n))


if __name__ == "__main__":
    main()


