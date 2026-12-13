#brute

def count_occurrences(arr, target):
    count = 0

    for i in range(len(arr)):
        if arr[i] == target:
            count += 1

    return count

#optimal

def count_occurrences(arr, target):

    low = 0 

    high = len(arr)-1

    first = -1
    last = -1

    upper = len(arr)

    answer = 0

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] >= target:
            first = mid
            high = mid - 1

        elif arr[mid] < target:
            low = mid + 1

    if first == -1 or arr[first] != target:
        return 0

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


   
    answer = last - first



    return answer