def linear_search(arr, target):
    for index, value in enumerate(arr):
        if value == target:
            return index
    return -1

print("\n--- Task 1: Linear Search ---")
arr_input = list(map(int, input("Enter list elements separated by space: ").split()))
target = int(input("Enter value to search: "))

result = linear_search(arr_input, target)
print("Index of target value:", result)