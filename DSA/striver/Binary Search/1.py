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

#


