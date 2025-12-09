from typing import Final


def classify_age_nested(age: int) -> str:

    if age < 0:
        return "Invalid age"
    else:
        if age <= 2:
            return "Infant"
        elif age <= 12:
            return "Child"
        elif age <= 17:
            return "Adolescent"
        elif age <= 24:
            return "Young Adult"
        elif age <= 44:
            return "Adult"
        elif age <= 64:
            return "Middle-aged"
        elif age <= 79:
            return "Senior"
        else:
            return "Elderly"


def classify_age_table(age: int) -> str:

    if age < 0:
        return "Invalid age"
    thresholds: list[tuple[int, str]] = [
        (2, "Infant"),
        (12, "Child"),
        (17, "Adolescent"),
        (24, "Young Adult"),
        (44, "Adult"),
        (64, "Middle-aged"),
        (79, "Senior"),
    ]
    for upper, label in thresholds:
        if age <= upper:
            return label
    return "Elderly"


def _read_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Please enter a valid integer.")


def main() -> None:
    TITLE: Final[str] = "Conditional Task: Age Classification"
    print(TITLE)
    print("=" * len(TITLE))

    age = _read_int("Enter age (integer): ")

    print("\nNested if-elif-else classification:")
    print(classify_age_nested(age))

    print("\nAlternative (table-driven) classification:")
    print(classify_age_table(age))


if __name__ == "__main__":
    main()


