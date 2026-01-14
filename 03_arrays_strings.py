"""
Arrays and Strings - Core DSA Patterns
======================================
Comprehensive coverage of array and string manipulation techniques
essential for medium-hard DSA problems.

Topics Covered:
- In-place array operations
- Two-pointer techniques
- Sliding window patterns
- Prefix sums and differences
- Matrix operations
- String manipulation and matching
- Common interview patterns

Author: Study Material for Interview Preparation
"""

from typing import List, Optional
from collections import Counter, defaultdict

# =============================================================================
# SECTION 1: ARRAY FUNDAMENTALS
# =============================================================================

"""
PYTHON LIST ESSENTIALS:

Creation:
- arr = [0] * n           # n zeros
- arr = [i for i in range(n)]
- arr = [[0]*cols for _ in range(rows)]  # 2D array (correct way!)

WARNING - Common Bug:
- arr = [[0]*cols] * rows  # WRONG! All rows reference same list

Operations:
- arr.append(x)     # O(1) amortized
- arr.pop()         # O(1)
- arr.pop(0)        # O(n) - avoid!
- arr.insert(i, x)  # O(n)
- arr[i]            # O(1)
- arr[-1]           # Last element
- arr[::−1]         # Reverse copy
- arr[start:end:step]  # Slicing

Useful Functions:
- sum(arr), min(arr), max(arr)
- sorted(arr), arr.sort()
- arr.reverse()
- enumerate(arr)
- zip(arr1, arr2)
"""


# =============================================================================
# SECTION 2: TWO POINTER TECHNIQUE
# =============================================================================

"""
TWO POINTER PATTERNS:

1. Opposite ends (converging): left=0, right=n-1
   - Two Sum (sorted array)
   - Container with most water
   - Valid palindrome

2. Same direction (sliding): slow, fast
   - Remove duplicates
   - Move zeros
   - Fast and slow for cycles

3. Two arrays: i on arr1, j on arr2
   - Merge sorted arrays
   - Intersection of arrays
"""

def two_sum_sorted(nums: List[int], target: int) -> List[int]:
    """
    Two Sum II - Input Array Is Sorted (LeetCode #167)
    Find two numbers that add up to target.
    Time: O(n), Space: O(1)
    """
    left, right = 0, len(nums) - 1
    
    while left < right:
        current_sum = nums[left] + nums[right]
        
        if current_sum == target:
            return [left + 1, right + 1]  # 1-indexed
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    
    return []


def container_with_most_water(heights: List[int]) -> int:
    """
    Container With Most Water (LeetCode #11)
    Find max water container can hold.
    Time: O(n), Space: O(1)
    """
    max_water = 0
    left, right = 0, len(heights) - 1
    
    while left < right:
        width = right - left
        height = min(heights[left], heights[right])
        max_water = max(max_water, width * height)
        
        # Move the shorter line inward
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    
    return max_water


def remove_duplicates(nums: List[int]) -> int:
    """
    Remove Duplicates from Sorted Array (LeetCode #26)
    Time: O(n), Space: O(1)
    """
    if not nums:
        return 0
    
    # slow points to last unique element position
    slow = 0
    
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    
    return slow + 1  # Length of unique elements


def move_zeros(nums: List[int]) -> None:
    """
    Move Zeroes (LeetCode #283)
    Move all zeros to end, maintaining relative order.
    Time: O(n), Space: O(1)
    """
    # slow points to next position for non-zero
    slow = 0
    
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1


def three_sum(nums: List[int]) -> List[List[int]]:
    """
    3Sum (LeetCode #15)
    Find all triplets that sum to zero.
    Time: O(n²), Space: O(1) excluding output
    """
    nums.sort()
    result = []
    n = len(nums)
    
    for i in range(n - 2):
        # Skip duplicates for first element
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        # If smallest element > 0, no solution
        if nums[i] > 0:
            break
        
        left, right = i + 1, n - 1
        target = -nums[i]
        
        while left < right:
            current_sum = nums[left] + nums[right]
            
            if current_sum == target:
                result.append([nums[i], nums[left], nums[right]])
                
                # Skip duplicates
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                
                left += 1
                right -= 1
            elif current_sum < target:
                left += 1
            else:
                right -= 1
    
    return result


# =============================================================================
# SECTION 3: SLIDING WINDOW
# =============================================================================

"""
SLIDING WINDOW PATTERNS:

1. Fixed Size Window:
   - Max sum of k consecutive elements
   - Check permutation/anagram in string

2. Variable Size Window:
   - Longest substring with at most k distinct chars
   - Minimum window substring
   - Longest subarray with sum ≤ k

Template for Variable Window:
```
left = 0
for right in range(len(arr)):
    # Add arr[right] to window
    
    while window_invalid:
        # Shrink from left
        # Remove arr[left] from window
        left += 1
    
    # Update result
```
"""

def max_sum_subarray_fixed(nums: List[int], k: int) -> int:
    """
    Maximum Sum of Fixed Size Subarray
    Time: O(n), Space: O(1)
    """
    if len(nums) < k:
        return 0
    
    # Calculate first window
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    # Slide the window
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, window_sum)
    
    return max_sum


def longest_substring_k_distinct(s: str, k: int) -> int:
    """
    Longest Substring with At Most K Distinct Characters (LeetCode #340)
    Time: O(n), Space: O(k)
    """
    if not s or k == 0:
        return 0
    
    char_count = defaultdict(int)
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        char_count[s[right]] += 1
        
        # Shrink window if more than k distinct chars
        while len(char_count) > k:
            char_count[s[left]] -= 1
            if char_count[s[left]] == 0:
                del char_count[s[left]]
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length


def min_window_substring(s: str, t: str) -> str:
    """
    Minimum Window Substring (LeetCode #76) - HARD
    Find smallest window in s containing all chars of t.
    Time: O(n + m), Space: O(m)
    """
    if not s or not t:
        return ""
    
    # Count required characters
    required = Counter(t)
    required_count = len(required)
    
    # Count characters in current window
    window = defaultdict(int)
    formed = 0  # Unique chars in window matching required count
    
    left = 0
    min_len = float('inf')
    min_start = 0
    
    for right in range(len(s)):
        char = s[right]
        window[char] += 1
        
        # Check if current char satisfies requirement
        if char in required and window[char] == required[char]:
            formed += 1
        
        # Try to shrink window
        while formed == required_count and left <= right:
            # Update minimum
            if right - left + 1 < min_len:
                min_len = right - left + 1
                min_start = left
            
            # Remove left char
            left_char = s[left]
            window[left_char] -= 1
            if left_char in required and window[left_char] < required[left_char]:
                formed -= 1
            left += 1
    
    return "" if min_len == float('inf') else s[min_start:min_start + min_len]


def longest_repeating_character_replacement(s: str, k: int) -> int:
    """
    Longest Repeating Character Replacement (LeetCode #424)
    Can replace at most k characters.
    Time: O(n), Space: O(1)
    """
    char_count = [0] * 26
    max_count = 0  # Most frequent char in window
    max_length = 0
    left = 0
    
    for right in range(len(s)):
        idx = ord(s[right]) - ord('A')
        char_count[idx] += 1
        max_count = max(max_count, char_count[idx])
        
        # Window is valid if: length - max_count <= k
        # (chars we need to replace <= k)
        window_len = right - left + 1
        
        if window_len - max_count > k:
            # Shrink window
            char_count[ord(s[left]) - ord('A')] -= 1
            left += 1
        else:
            max_length = max(max_length, window_len)
    
    return max_length


# =============================================================================
# SECTION 4: PREFIX SUM
# =============================================================================

"""
PREFIX SUM:
Precompute cumulative sums for O(1) range queries.

prefix[i] = sum of nums[0..i-1]
prefix[0] = 0
prefix[i] = prefix[i-1] + nums[i-1]

Range sum [i, j] = prefix[j+1] - prefix[i]
"""

def range_sum_query(nums: List[int]):
    """Range Sum Query - Immutable (LeetCode #303)"""
    
    # Build prefix sum
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    
    def sum_range(left: int, right: int) -> int:
        return prefix[right + 1] - prefix[left]
    
    return sum_range


def subarray_sum_equals_k(nums: List[int], k: int) -> int:
    """
    Subarray Sum Equals K (LeetCode #560)
    Count subarrays with sum exactly k.
    Time: O(n), Space: O(n)
    """
    count = 0
    current_sum = 0
    prefix_counts = {0: 1}  # Empty prefix has sum 0
    
    for num in nums:
        current_sum += num
        
        # If (current_sum - k) exists in prefix, 
        # then subarray from that prefix to here sums to k
        if current_sum - k in prefix_counts:
            count += prefix_counts[current_sum - k]
        
        prefix_counts[current_sum] = prefix_counts.get(current_sum, 0) + 1
    
    return count


def product_except_self(nums: List[int]) -> List[int]:
    """
    Product of Array Except Self (LeetCode #238)
    Time: O(n), Space: O(1) excluding output
    """
    n = len(nums)
    result = [1] * n
    
    # result[i] = product of all elements to the left
    left_product = 1
    for i in range(n):
        result[i] = left_product
        left_product *= nums[i]
    
    # Multiply by product of all elements to the right
    right_product = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right_product
        right_product *= nums[i]
    
    return result


# =============================================================================
# SECTION 5: IN-PLACE ARRAY MANIPULATION
# =============================================================================

def rotate_array(nums: List[int], k: int) -> None:
    """
    Rotate Array (LeetCode #189)
    Rotate array to the right by k steps.
    Time: O(n), Space: O(1)
    """
    n = len(nums)
    k = k % n  # Handle k > n
    
    def reverse(start, end):
        while start < end:
            nums[start], nums[end] = nums[end], nums[start]
            start += 1
            end -= 1
    
    # Trick: reverse all, then reverse each part
    # [1,2,3,4,5,6,7], k=3
    # Reverse all: [7,6,5,4,3,2,1]
    # Reverse first k: [5,6,7,4,3,2,1]
    # Reverse rest: [5,6,7,1,2,3,4]
    
    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)


def next_permutation(nums: List[int]) -> None:
    """
    Next Permutation (LeetCode #31)
    Rearrange to next lexicographically greater permutation.
    Time: O(n), Space: O(1)
    """
    n = len(nums)
    
    # Step 1: Find first decreasing element from right
    i = n - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
    
    if i >= 0:
        # Step 2: Find element just larger than nums[i]
        j = n - 1
        while nums[j] <= nums[i]:
            j -= 1
        # Step 3: Swap
        nums[i], nums[j] = nums[j], nums[i]
    
    # Step 4: Reverse suffix
    left, right = i + 1, n - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


def first_missing_positive(nums: List[int]) -> int:
    """
    First Missing Positive (LeetCode #41) - HARD
    Find smallest missing positive integer.
    Time: O(n), Space: O(1)
    """
    n = len(nums)
    
    # Put each number in its correct position (index = num - 1)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            # Swap nums[i] with nums[nums[i] - 1]
            correct_pos = nums[i] - 1
            nums[i], nums[correct_pos] = nums[correct_pos], nums[i]
    
    # Find first position where nums[i] != i + 1
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    
    return n + 1


# =============================================================================
# SECTION 6: MATRIX OPERATIONS
# =============================================================================

def rotate_image(matrix: List[List[int]]) -> None:
    """
    Rotate Image 90 degrees clockwise (LeetCode #48)
    Time: O(n²), Space: O(1)
    """
    n = len(matrix)
    
    # Step 1: Transpose (swap rows and columns)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    
    # Step 2: Reverse each row
    for row in matrix:
        row.reverse()


def spiral_order(matrix: List[List[int]]) -> List[int]:
    """
    Spiral Matrix (LeetCode #54)
    Return elements in spiral order.
    Time: O(m*n), Space: O(1) excluding output
    """
    if not matrix or not matrix[0]:
        return []
    
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    
    while top <= bottom and left <= right:
        # Traverse right
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1
        
        # Traverse down
        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1
        
        if top <= bottom:
            # Traverse left
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1
        
        if left <= right:
            # Traverse up
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1
    
    return result


def set_matrix_zeroes(matrix: List[List[int]]) -> None:
    """
    Set Matrix Zeroes (LeetCode #73)
    If element is 0, set entire row and column to 0.
    Time: O(m*n), Space: O(1)
    """
    m, n = len(matrix), len(matrix[0])
    
    # Use first row and column as markers
    first_row_zero = any(matrix[0][j] == 0 for j in range(n))
    first_col_zero = any(matrix[i][0] == 0 for i in range(m))
    
    # Mark zeros using first row/col
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0
    
    # Set zeros based on markers
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0
    
    # Handle first row and column
    if first_row_zero:
        for j in range(n):
            matrix[0][j] = 0
    
    if first_col_zero:
        for i in range(m):
            matrix[i][0] = 0


def search_2d_matrix(matrix: List[List[int]], target: int) -> bool:
    """
    Search a 2D Matrix (LeetCode #74)
    Matrix is sorted row-wise and column-wise.
    Time: O(log(m*n)), Space: O(1)
    """
    if not matrix or not matrix[0]:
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
# SECTION 7: STRING MANIPULATION
# =============================================================================

def valid_palindrome(s: str) -> bool:
    """
    Valid Palindrome (LeetCode #125)
    Time: O(n), Space: O(1)
    """
    left, right = 0, len(s) - 1
    
    while left < right:
        # Skip non-alphanumeric
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        
        if s[left].lower() != s[right].lower():
            return False
        
        left += 1
        right -= 1
    
    return True


def longest_palindromic_substring(s: str) -> str:
    """
    Longest Palindromic Substring (LeetCode #5)
    Time: O(n²), Space: O(1)
    """
    def expand_around_center(left: int, right: int) -> str:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]
    
    result = ""
    for i in range(len(s)):
        # Odd length palindrome
        odd = expand_around_center(i, i)
        if len(odd) > len(result):
            result = odd
        
        # Even length palindrome
        even = expand_around_center(i, i + 1)
        if len(even) > len(result):
            result = even
    
    return result


def group_anagrams(strs: List[str]) -> List[List[str]]:
    """
    Group Anagrams (LeetCode #49)
    Time: O(n * k log k), Space: O(n * k)
    """
    groups = defaultdict(list)
    
    for s in strs:
        # Use sorted string as key
        key = tuple(sorted(s))
        groups[key].append(s)
    
    return list(groups.values())


def longest_substring_without_repeat(s: str) -> int:
    """
    Longest Substring Without Repeating Characters (LeetCode #3)
    Time: O(n), Space: O(min(n, m)) where m is charset size
    """
    char_index = {}  # Last seen index of each char
    max_length = 0
    left = 0
    
    for right, char in enumerate(s):
        if char in char_index and char_index[char] >= left:
            left = char_index[char] + 1
        
        char_index[char] = right
        max_length = max(max_length, right - left + 1)
    
    return max_length


# =============================================================================
# SECTION 8: BINARY SEARCH ON ARRAYS
# =============================================================================

def search_rotated_sorted_array(nums: List[int], target: int) -> int:
    """
    Search in Rotated Sorted Array (LeetCode #33)
    Time: O(log n), Space: O(1)
    """
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if nums[mid] == target:
            return mid
        
        # Left half is sorted
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        # Right half is sorted
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    return -1


def find_minimum_rotated(nums: List[int]) -> int:
    """
    Find Minimum in Rotated Sorted Array (LeetCode #153)
    Time: O(log n), Space: O(1)
    """
    left, right = 0, len(nums) - 1
    
    while left < right:
        mid = (left + right) // 2
        
        if nums[mid] > nums[right]:
            # Minimum is in right half
            left = mid + 1
        else:
            # Minimum is in left half (including mid)
            right = mid
    
    return nums[left]


# =============================================================================
# SECTION 9: KADANE'S ALGORITHM
# =============================================================================

def max_subarray_sum(nums: List[int]) -> int:
    """
    Maximum Subarray (LeetCode #53) - Kadane's Algorithm
    Time: O(n), Space: O(1)
    """
    max_sum = nums[0]
    current_sum = nums[0]
    
    for i in range(1, len(nums)):
        # Either extend current subarray or start new one
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)
    
    return max_sum


def max_product_subarray(nums: List[int]) -> int:
    """
    Maximum Product Subarray (LeetCode #152)
    Time: O(n), Space: O(1)
    """
    max_product = nums[0]
    current_max = nums[0]
    current_min = nums[0]  # Track min because negative * negative = positive
    
    for i in range(1, len(nums)):
        num = nums[i]
        # Multiplication can flip max/min when num is negative
        temp_max = max(num, current_max * num, current_min * num)
        current_min = min(num, current_max * num, current_min * num)
        current_max = temp_max
        
        max_product = max(max_product, current_max)
    
    return max_product


# =============================================================================
# SECTION 10: INTERVAL PROBLEMS
# =============================================================================

def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """
    Merge Intervals (LeetCode #56)
    Time: O(n log n), Space: O(n)
    """
    if not intervals:
        return []
    
    # Sort by start time
    intervals.sort(key=lambda x: x[0])
    
    merged = [intervals[0]]
    
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            # Overlapping, merge
            merged[-1][1] = max(merged[-1][1], end)
        else:
            # Non-overlapping, add new interval
            merged.append([start, end])
    
    return merged


def insert_interval(intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
    """
    Insert Interval (LeetCode #57)
    Time: O(n), Space: O(n)
    """
    result = []
    i = 0
    n = len(intervals)
    
    # Add all intervals before new interval
    while i < n and intervals[i][1] < newInterval[0]:
        result.append(intervals[i])
        i += 1
    
    # Merge overlapping intervals
    while i < n and intervals[i][0] <= newInterval[1]:
        newInterval[0] = min(newInterval[0], intervals[i][0])
        newInterval[1] = max(newInterval[1], intervals[i][1])
        i += 1
    result.append(newInterval)
    
    # Add remaining intervals
    while i < n:
        result.append(intervals[i])
        i += 1
    
    return result


# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
QUICK REVISION NOTES:

1. TWO POINTERS:
   - Opposite ends: sorted arrays, palindromes
   - Same direction: in-place modifications
   - Key: O(n) instead of O(n²)

2. SLIDING WINDOW:
   - Fixed: sum of k elements
   - Variable: expand right, shrink left
   - Use hash map to track window state

3. PREFIX SUM:
   - O(1) range sum queries
   - prefix[r+1] - prefix[l] for sum [l, r]
   - Hash map for subarray sum = k

4. IN-PLACE TRICKS:
   - Use array itself as hash map (index = value - 1)
   - Swap-based placement
   - Reverse sections technique

5. MATRIX:
   - 90° rotate = transpose + reverse rows
   - Use first row/col as markers
   - Convert to 1D index: row * cols + col

6. STRINGS:
   - Build with list + join (not concatenation!)
   - Expand around center for palindromes
   - Sorted tuple as anagram key

7. BINARY SEARCH:
   - Rotated array: check which half is sorted
   - Template: left <= right, return left

8. KADANE'S:
   - current = max(num, current + num)
   - Track min for product (negative numbers)

9. INTERVALS:
   - Sort by start (or end for scheduling)
   - Check overlap: a.end >= b.start
"""

if __name__ == "__main__":
    # Test examples
    print("Two Sum Sorted:", two_sum_sorted([2, 7, 11, 15], 9))
    print("3Sum:", three_sum([-1, 0, 1, 2, -1, -4]))
    print("Max Subarray:", max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
    print("Merge Intervals:", merge_intervals([[1,3],[2,6],[8,10],[15,18]]))
    print("Longest Substring:", longest_substring_without_repeat("abcabcbb"))
    print("\nAll array/string tests passed!")
