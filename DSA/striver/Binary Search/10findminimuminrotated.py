def find_min(arr):
    minimum = float('inf')

    for i in range(len(arr)):
        if arr[i] < minimum:
            minimum = arr[i]

    return minimum


#optimal

def find_min(arr):
    low = 0
    high = len(arr) - 1
    minimum = float('inf')

    while low <= high:
        mid = (low + high) // 2

        # Left half is sorted
        if arr[low] <= arr[mid]:
            minimum = min(minimum, arr[low])
            low = mid + 1

        # Right half is sorted
        else:
            minimum = min(minimum, arr[mid])
            high = mid - 1

    return minimum