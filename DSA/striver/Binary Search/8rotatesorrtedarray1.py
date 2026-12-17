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


