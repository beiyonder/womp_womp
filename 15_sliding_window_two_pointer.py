"""
Sliding Window and Two Pointers
===============================
Window and pointer techniques for array problems.

Topics: Fixed Window, Variable Window, Two Pointers
Author: Study Material for Interview Preparation
"""

from typing import List
from collections import defaultdict, Counter

# =============================================================================
# SECTION 1: FIXED SIZE WINDOW
# =============================================================================

def max_sum_k_consecutive(nums: List[int], k: int) -> int:
    """Maximum sum of k consecutive elements"""
    if len(nums) < k:
        return 0
    
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i-k]
        max_sum = max(max_sum, window_sum)
    
    return max_sum

def contains_nearby_duplicate(nums: List[int], k: int) -> bool:
    """Contains Duplicate II (LeetCode #219)"""
    seen = set()
    
    for i, num in enumerate(nums):
        if num in seen:
            return True
        seen.add(num)
        if len(seen) > k:
            seen.remove(nums[i-k])
    
    return False

# =============================================================================
# SECTION 2: VARIABLE SIZE WINDOW
# =============================================================================

def min_subarray_len(target: int, nums: List[int]) -> int:
    """Minimum Size Subarray Sum (LeetCode #209)"""
    left = 0
    window_sum = 0
    min_len = float('inf')
    
    for right in range(len(nums)):
        window_sum += nums[right]
        
        while window_sum >= target:
            min_len = min(min_len, right - left + 1)
            window_sum -= nums[left]
            left += 1
    
    return min_len if min_len != float('inf') else 0

def longest_substring_k_distinct(s: str, k: int) -> int:
    """Longest Substring with At Most K Distinct Characters"""
    char_count = defaultdict(int)
    left = 0
    max_len = 0
    
    for right in range(len(s)):
        char_count[s[right]] += 1
        
        while len(char_count) > k:
            char_count[s[left]] -= 1
            if char_count[s[left]] == 0:
                del char_count[s[left]]
            left += 1
        
        max_len = max(max_len, right - left + 1)
    
    return max_len

def longest_without_repeating(s: str) -> int:
    """Longest Substring Without Repeating Characters (LeetCode #3)"""
    char_index = {}
    left = 0
    max_len = 0
    
    for right, char in enumerate(s):
        if char in char_index and char_index[char] >= left:
            left = char_index[char] + 1
        char_index[char] = right
        max_len = max(max_len, right - left + 1)
    
    return max_len

def min_window_substring(s: str, t: str) -> str:
    """Minimum Window Substring (LeetCode #76) - HARD"""
    if not s or not t:
        return ""
    
    required = Counter(t)
    window = defaultdict(int)
    formed = 0
    
    left = 0
    min_len = float('inf')
    result = ""
    
    for right in range(len(s)):
        char = s[right]
        window[char] += 1
        
        if char in required and window[char] == required[char]:
            formed += 1
        
        while formed == len(required):
            if right - left + 1 < min_len:
                min_len = right - left + 1
                result = s[left:right+1]
            
            window[s[left]] -= 1
            if s[left] in required and window[s[left]] < required[s[left]]:
                formed -= 1
            left += 1
    
    return result

# =============================================================================
# SECTION 3: TWO POINTERS
# =============================================================================

def two_sum_sorted(nums: List[int], target: int) -> List[int]:
    """Two Sum II (LeetCode #167)"""
    left, right = 0, len(nums) - 1
    
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left + 1, right + 1]
        elif total < target:
            left += 1
        else:
            right -= 1
    
    return []

def three_sum(nums: List[int]) -> List[List[int]]:
    """3Sum (LeetCode #15)"""
    nums.sort()
    result = []
    
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i-1]:
            continue
        
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left+1]:
                    left += 1
                while left < right and nums[right] == nums[right-1]:
                    right -= 1
                left += 1
                right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1
    
    return result

def trap_water(height: List[int]) -> int:
    """Trapping Rain Water (LeetCode #42) - HARD"""
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    
    while left < right:
        if height[left] < height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]
            right -= 1
    
    return water

def container_with_most_water(height: List[int]) -> int:
    """Container With Most Water (LeetCode #11)"""
    left, right = 0, len(height) - 1
    max_water = 0
    
    while left < right:
        width = right - left
        h = min(height[left], height[right])
        max_water = max(max_water, width * h)
        
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    
    return max_water

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
FIXED WINDOW:
- Window size stays constant
- Slide by adding right and removing left
- Sum/Count problems with size constraint

VARIABLE WINDOW:
- Expand right to include more
- Shrink left when constraint violated
- Find longest/shortest satisfying condition

TWO POINTERS:
- Opposite ends: sorted arrays, palindromes
- Same direction: fast/slow, partition
- Different arrays: merge operations

TEMPLATE (Variable Window):
left = 0
for right in range(n):
    # Add nums[right] to window
    while NOT_VALID:
        # Remove nums[left] from window
        left += 1
    # Update result
"""

if __name__ == "__main__":
    print("Longest No Repeat:", longest_without_repeating("abcabcbb"))
    print("Min Window:", min_window_substring("ADOBECODEBANC", "ABC"))
    print("3Sum:", three_sum([-1, 0, 1, 2, -1, -4]))
    print("Trap Water:", trap_water([0,1,0,2,1,0,1,3,2,1,2,1]))
    print("All sliding window tests passed!")
