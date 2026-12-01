#binary search iterative
arr = [1, 3, 5, 7, 9, 11, 13]
target = 9

low = 0 

high = len(arr)-1



found = False

while low <= high:
    mid = (low + high) // 2

    if arr[mid] == target:
        print("Found:", target)
        found = True
        break

    elif arr[mid] < target:
        low = mid + 1

    else:
        high = mid - 1

if not found:
    print("Not found")

#binary search iterative - return index

low = 0 

high = len(arr)-1

ind = -1

while low <= high:
    mid = (low + high) // 2

    if arr[mid] == target:
        ind = mid
        break

    elif arr[mid] < target:
        low = mid + 1

    else:
        high = mid - 1

print(ind)

#binary search recursive

def binary_search(arr, target, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)

    else:
        return binary_search(arr, target, low, mid - 1)


arr = [1, 3, 5, 7, 9, 11, 13]
target = 9

print(binary_search(arr, target, 0, len(arr) - 1))


