# Binary search is an efficient algorithm used to find the position of a target value within a sorted array.

# Binary search time complexity : O(log n)

# example problem : 

"""
Input:
arr = [10, 20, 30, 40, 50, 60, 70]
target = 60

Output:
5

"""

def binarysearch(arr,target):
    
    low = 0
    high = len(arr)-1
    
    while low<=high:
        mid = (low+high)//2
        
        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            low = mid + 1
        else:
            high = mid - 1
    return False
    


arr = [10, 20, 30, 40, 50, 60, 70]
target = 60
result = binarysearch(arr,target)
print(result)                   # complexity : O(log n), space complexity : O(1)


