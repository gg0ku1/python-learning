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

    while low < high:
        mid = (low + high) // 2

        if arr[mid] > arr[high]:
            low = mid + 1
        else:
            high = mid

    return arr[low]