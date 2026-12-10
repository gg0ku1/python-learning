#brute

def find_floor_ceil(arr, target):
    n = len(arr)

    floor = -1
    ceil = -1

    for i in range(n):
        if arr[i]>= target:
            ceil = arr[i]
            break

        if arr[i]<= target:
            floor = arr[i]

    return floor, ceil

#optimal

def find_floor_ceil(arr, target):
    low = 0
    high = len(arr) - 1

    floor = -1
    ceil = -1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            floor = target
            ceil = target
            return floor, ceil

        elif arr[mid] < target:
            floor = arr[mid]
            low = mid + 1

        else:
           ceil = arr[mid]
           high = mid - 1

    return floor, ceil