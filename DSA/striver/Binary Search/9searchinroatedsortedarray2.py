#brute

def search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return True

    return False

#optimal

def search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == arr [low] == arr[high]:
            low = low +1
            high = high - 1
            continue

        if arr[mid] == target:
            return True

        if arr[low] <= arr[mid] :
            if arr[low] <= target <= arr[mid]:
                high = mid - 1
            else:
                low = mid + 1

        else:
            if arr[mid] <= target <= arr[high]:
                low = mid + 1
            else:
                high = mid - 1

    return False