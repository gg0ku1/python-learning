
def find_min(arr):
    low = 0
    high = len(arr) - 1

    while low < high:
        mid = (low + high) // 2

        if arr[mid] > arr[high]:
            low = mid + 1
        else:
            high = mid

    return low

#So, uh, if the array is rotated and if the mid is greater than the high element, then it 
# will be almost guaranteed that the minimum element will be on the
#  right side of the array. Because the right side of the array will contain all the smaller elements