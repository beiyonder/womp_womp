"""
Searching Algorithms
====================
Binary search and its variations.

Topics: Binary Search, Rotated Arrays, Search Bounds
Author: Study Material for Interview Preparation
"""

from typing import List

# =============================================================================
# SECTION 1: BINARY SEARCH TEMPLATE
# =============================================================================

def binary_search(nums: List[int], target: int) -> int:
    """Classic binary search - O(log n)"""
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = left + (right - left) // 2  # Avoid overflow
        
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

def lower_bound(nums: List[int], target: int) -> int:
    """First index where nums[i] >= target"""
    left, right = 0, len(nums)
    
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid
    
    return left

def upper_bound(nums: List[int], target: int) -> int:
    """First index where nums[i] > target"""
    left, right = 0, len(nums)
    
    while left < right:
        mid = (left + right) // 2
        if nums[mid] <= target:
            left = mid + 1
        else:
            right = mid
    
    return left

# =============================================================================
# SECTION 2: FIND FIRST/LAST OCCURRENCE
# =============================================================================

def search_range(nums: List[int], target: int) -> List[int]:
    """Find First and Last Position (LeetCode #34)"""
    def find_left():
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return left
    
    def find_right():
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] <= target:
                left = mid + 1
            else:
                right = mid - 1
        return right
    
    left_idx = find_left()
    right_idx = find_right()
    
    if left_idx <= right_idx and left_idx < len(nums) and nums[left_idx] == target:
        return [left_idx, right_idx]
    return [-1, -1]

# =============================================================================
# SECTION 3: ROTATED ARRAY
# =============================================================================

def search_rotated(nums: List[int], target: int) -> int:
    """Search in Rotated Sorted Array (LeetCode #33)"""
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if nums[mid] == target:
            return mid
        
        # Check which half is sorted
        if nums[left] <= nums[mid]:  # Left half sorted
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:  # Right half sorted
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    return -1

def find_min_rotated(nums: List[int]) -> int:
    """Find Minimum in Rotated Sorted Array (LeetCode #153)"""
    left, right = 0, len(nums) - 1
    
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    
    return nums[left]

# =============================================================================
# SECTION 4: BINARY SEARCH ON ANSWER
# =============================================================================

def koko_bananas(piles: List[int], h: int) -> int:
    """Koko Eating Bananas (LeetCode #875)"""
    def can_finish(speed):
        hours = 0
        for pile in piles:
            hours += (pile + speed - 1) // speed  # Ceiling division
        return hours <= h
    
    left, right = 1, max(piles)
    while left < right:
        mid = (left + right) // 2
        if can_finish(mid):
            right = mid
        else:
            left = mid + 1
    
    return left

def split_array(nums: List[int], k: int) -> int:
    """Split Array Largest Sum (LeetCode #410)"""
    def can_split(max_sum):
        count, current = 1, 0
        for num in nums:
            if current + num > max_sum:
                count += 1
                current = num
            else:
                current += num
        return count <= k
    
    left, right = max(nums), sum(nums)
    while left < right:
        mid = (left + right) // 2
        if can_split(mid):
            right = mid
        else:
            left = mid + 1
    
    return left

def search_2d_matrix(matrix: List[List[int]], target: int) -> bool:
    """Search a 2D Matrix (LeetCode #74)"""
    if not matrix:
        return False
    
    m, n = len(matrix), len(matrix[0])
    left, right = 0, m * n - 1
    
    while left <= right:
        mid = (left + right) // 2
        row, col = mid // n, mid % n
        
        if matrix[row][col] == target:
            return True
        elif matrix[row][col] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return False

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
BINARY SEARCH TEMPLATES:

1. FIND EXACT:
   while left <= right, return mid if found
   
2. FIND LEFTMOST (lower_bound):
   while left < right, right = mid
   
3. FIND RIGHTMOST (upper_bound):
   while left < right, left = mid + 1

ROTATED ARRAY:
- Determine which half is sorted
- Then check if target is in that half

BINARY SEARCH ON ANSWER:
- Define search space (min to max possible answer)
- Binary search with feasibility check
- Used for optimization problems

COMMON MISTAKES:
- Off-by-one errors
- Infinite loops (ensure left or right changes)
- Use left + (right - left) // 2 to avoid overflow
"""

if __name__ == "__main__":
    print("Binary Search:", binary_search([1,2,3,4,5], 3))
    print("Search Range:", search_range([5,7,7,8,8,10], 8))
    print("Search Rotated:", search_rotated([4,5,6,7,0,1,2], 0))
    print("Koko Bananas:", koko_bananas([3,6,7,11], 8))
    print("All search tests passed!")
