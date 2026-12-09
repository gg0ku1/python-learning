#brute
 
def search_insert(nums, target):
    n = len(nums)

    for i in range(n):
        if nums[i] >= target:
            return i

    return n

#optimal

nums = [1, 3, 5, 6]
target = 7

low = 0 

high = len(nums)-1

ind = len(nums)

while low <= high:
    mid = (low + high) // 2

    if nums[mid] >= target:
        ind = mid
        high = mid - 1

    elif nums[mid] < target:
        low = mid + 1

print(ind)