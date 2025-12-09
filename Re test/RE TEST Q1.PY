import random
import time

def bubble_sort(arr):
    a = arr[:]  # work on a copy
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:  # already sorted
            break
    return a

def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def time_fn(fn, data):
    start = time.perf_counter()
    result = fn(data)
    elapsed = time.perf_counter() - start
    return result, elapsed

if __name__ == "__main__":
    try:
        size = int(input("Enter number of elements to sort: ").strip())
        if size < 0:
            raise ValueError("Size must be non-negative.")
    except ValueError as exc:
        print(f"Invalid size: {exc}")
        raise SystemExit(1)

    mode = input("Enter numbers separated by space or leave empty for random: ").strip()
    if mode:
        parts = mode.split()
        if len(parts) != size:
            print(f"Expected {size} numbers, got {len(parts)}.")
            raise SystemExit(1)
        try:
            data = [int(x) for x in parts]
        except ValueError:
            print("All inputs must be integers.")
            raise SystemExit(1)
    else:
        data = [random.randint(0, 10_000) for _ in range(size)]

    bubble_sorted, t_bubble = time_fn(bubble_sort, data)
    insertion_sorted, t_insertion = time_fn(insertion_sort, data)

    assert bubble_sorted == insertion_sorted == sorted(data), "Sort mismatch"

    print(f"Input size: {size}")
    print(f"Bubble Sort   : {t_bubble:.6f} s")
    print(f"Insertion Sort: {t_insertion:.6f} s")

    