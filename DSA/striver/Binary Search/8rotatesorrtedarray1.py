original = [1, 2, 3, 4, 5, 6, 7]
rotated = [4, 5, 6, 7, 1, 2, 3]

#brute force

arr = [4, 5, 6, 7, 0, 1, 2]
target = 0

# Output: 4

def search(arr, target):
    for i in range(len(arr)):
        if arr[i]== target:
            return i

        
    return -1



#optimal

def search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid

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

    return -1
