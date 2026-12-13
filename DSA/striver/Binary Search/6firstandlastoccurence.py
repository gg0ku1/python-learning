#brute

def search_range(arr, target):
    n = len(arr)

    first = -1
    last = -1

    for i in range(n):
        if arr[i] == target and first == -1:
            first = i

        if arr[i]== target:
            last = i

    return [first, last]

#optimal

def search_range(arr, target):

    low = 0 

    high = len(arr)-1

    first = -1
    last = -1

    upper = len(arr)

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] >= target:
            first = mid
            high = mid - 1

        elif arr[mid] < target:
            low = mid + 1

    if first == -1 or arr[first] != target:
        return [-1, -1]

    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] > target:
            upper = mid
            high = mid - 1
        else:
            low = mid + 1

    last = upper - 1




    return [first, last]