#brute force

def upper_bound(arr, target):
    n = len(arr)

    for i in range(n):
        if arr[i] > target:
            return i


    return n

#binary search - optimal
arr = [1, 2, 4, 4, 4, 6, 8]
target = 4

low = 0 

high = len(arr)-1

ind = len(arr)

while low <= high:
    mid = (low + high) // 2

    if arr[mid] > target:
        ind = mid
        high = mid - 1

    elif arr[mid] < target:
        low = mid + 1

print(ind)