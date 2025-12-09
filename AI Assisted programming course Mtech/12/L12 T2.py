def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

print("\n--- Task 2: Bubble Sort ---")
arr_input2 = list(map(int, input("Enter list of numbers to sort: ").split()))
sorted_list = bubble_sort(arr_input2)

print("Sorted Output:", sorted_list)
