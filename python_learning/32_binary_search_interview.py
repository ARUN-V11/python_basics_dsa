"""
First Occurrence of an Element in a Sorted Array
Input:
arr = [10, 20, 20, 20, 30, 40, 50]
target = 20

Output:
1


Input:
arr = [10, 20, 20, 20, 30, 40, 50]
target = 30

Output:
4

"""

def firstoccurancybinary(arr,target):
    
    low = 0
    high = len(arr)-1
    ans = -1
    
    while low<=high:
        mid = (low+high)//2
        
        if arr[mid]==target:
            ans = mid
            high = mid - 1
            
        elif arr[mid] < target:
            low = mid + 1
        
        else:
            high = mid - 1 
        
            
    return ans

arr = [10, 20, 20, 20, 30, 40, 50]
target = 30

fistoccurance = firstoccurancybinary(arr,target)
print(fistoccurance)        # complexity : O(log n) , space complexity : O(1)


"""
Last occurence in sorted array:

arr = [10, 20, 20, 20, 30, 40, 50]
target = 20

Output: 3

"""

def lastOccurrence(arr,target):

    low = 0
    high = len(arr)-1
    ans = -1

    while low <= high:

        mid = (low + high)//2

        if arr[mid] == target:
            ans = mid
            low = mid + 1

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return ans


arr = [10, 20, 20, 20, 30, 40, 50]
target = 20

last = lastOccurrence(arr,target)
print(last)                     # complexity : O(log n) , space complexity : O(n)


"""
Count of occurrence:

arr = [10, 20, 20, 20, 30, 40, 50]
target = 20

Output: 3

"""

def firstoccurancybinary(arr,target):
    
    low = 0
    high = len(arr)-1
    ans = -1
    
    while low<=high:
        mid = (low+high)//2
        
        if arr[mid]==target:
            ans = mid
            high = mid - 1
            
        elif arr[mid] < target:
            low = mid + 1
        
        else:
            high = mid - 1 
        
            
    return ans
    
def lastoccurancybinary(arr,target):
    
    low = 0
    high = len(arr)-1
    ans = -1
    
    while low <= high:
        mid = (low+high)//2
        
        if arr[mid] == target:
            ans = mid
            low = mid + 1
        
        elif arr[mid] < target:
            low = mid + 1
        
        else:
            high = mid - 1
            
    return ans
            

arr = [10, 20, 20, 20, 30, 40, 50]
target = 20

first = firstoccurancybinary(arr,target)
last = lastoccurancybinary(arr,target)


if first != -1 and last != -1:
    count = (last - first) + 1
    print(count)
else:
    print(False)        # complexity : O(log n) + O(log m) = O(log n) , space complexity : O(1)


"""
Search insert position:

arr = [10, 20, 30, 40, 50]
target = 30

Output: 2

"""

def firstoccurancybinary(arr,target):
    
    low = 0
    high = len(arr)-1
    
    
    while low<=high:
        mid = (low+high)//2
        
        if arr[mid]==target:
            return mid
            
        elif arr[mid] < target:
            low = mid + 1
        
        else:
            high = mid - 1 
    
    return low              
    
            
arr = [10, 20, 30, 40, 50]
target = 30


first = firstoccurancybinary(arr,target)
print(first)        # complexity : O(log n) , space complexity : O(1)


"""
Lower bound:

Find the Lower Bound
Problem statement:

Given a sorted array of integers arr and an integer target, find the index of the first element that is greater than or equal to the target.

If no such element exists, return -1.

Input:
arr = [10, 20, 20, 20, 30, 40, 50]
target = 20

Output:
1

Input:
arr = [10, 20, 30, 40, 50]
target = 35

Output:
3

Input:
arr = [10, 20, 30, 40, 50]
target = 60

Output:
-1

"""

def lowerbound(arr,target):
    
    low = 0
    high = len(arr)-1
    
    ans = -1
    
    while low<=high:
        
        mid = (low+high)//2
        
        if arr[mid] >= target:
            ans = mid
            high = mid - 1
        
        else:
            
            low = mid + 1
            
    return ans


arr = [10, 20, 20, 20, 50]
target = 60

low  = lowerbound(arr,target)
print(low)                      # complexity : O(log n) , space complexity : O(1)


"""
Upper Bound:

Find the Upper Bound
Problem statement:

Given a sorted array of integers arr and an integer target, find the index of the first element that is strictly greater than the target.

If no such element exists, return -1.


Input:
arr = [10, 20, 20, 20, 30, 40, 50]
target = 20

Output:
4

Input:
arr = [10, 20, 20, 20, 30, 40, 50]
target = 20

Output:
4


Input:
arr = [10, 20, 30, 40, 50]
target = 35

Output:
3

"""

def upperbound(arr,target):
    
    low = 0
    high = len(arr)-1
    
    ans = -1
    
    while low<=high:
        
        mid = (low+high)//2
        
        if arr[mid] > target:
            ans = mid
            high = mid - 1
        
        else:
            
            low = mid + 1
            
    return ans


arr = [10, 20, 20, 20, 50]
target = 60

upper  = upperbound(arr,target)
print(upper)                      # complexity : O(log n) , space complexity : O(1)

"""
Find Floor in a Sorted Array
Problem statement:

Given a sorted array of integers arr and an integer target, find the index of the largest element that is smaller than or equal to the target.

If no such element exists, return -1.

Input:
arr = [10, 20, 20, 20, 30, 40, 50]
target = 25

Output:
3


Input:
arr = [10, 20, 30, 40, 50]
target = 35

Output:
2

"""


def floor(arr,target):
    
    low = 0
    high = len(arr)-1
    
    ans = -1
    
    while low<=high:
        
        mid = (low+high)//2
        
        if arr[mid] <= target:
            ans = mid
            low = mid + 1
        
        else:
            
            high = mid - 1
            
    return ans


arr = [10, 20, 20, 20, 50]
target = 20

flo  = floor(arr,target)
print(flo)                  # complexity : O(log n) , space complexity : O(1)


"""

Find Ceil in a Sorted Array
Problem statement:

Given a sorted array of integers arr and an integer target, find the index of the smallest element that is greater than or equal to the target.

If no such element exists, return -1.

Input:
arr = [10, 20, 20, 20, 30, 40, 50]
target = 25

Output:
4

"""

def ceil(arr,target):
    
    low = 0
    high = len(arr)-1
    
    ans = -1
    
    while low<=high:
        
        mid = (low+high)//2
        
        if arr[mid] >= target:
            ans = mid
            high = mid -1
        
        else:
            low = mid + 1
            
    return ans


arr = [10, 20, 20, 20, 50]
target = 20

cei  = ceil(arr,target)
print(cei)                  # complexity : O(log n) , space complexity : O(1)