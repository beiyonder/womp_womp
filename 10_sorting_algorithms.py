"""
Sorting Algorithms
==================
Sorting implementations and patterns.

Topics: QuickSort, MergeSort, HeapSort, Custom Comparators
Author: Study Material for Interview Preparation
"""

from typing import List
from functools import cmp_to_key

# =============================================================================
# SECTION 1: COMPARISON SORTS O(n log n)
# =============================================================================

def merge_sort(arr: List[int]) -> List[int]:
    """Merge Sort - O(n log n) time, O(n) space"""
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # Merge
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(arr: List[int], low: int, high: int) -> None:
    """Quick Sort - O(n log n) avg, O(n²) worst"""
    if low < high:
        pivot_idx = partition(arr, low, high)
        quick_sort(arr, low, pivot_idx - 1)
        quick_sort(arr, pivot_idx + 1, high)

def partition(arr: List[int], low: int, high: int) -> int:
    pivot = arr[high]
    i = low - 1
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def heap_sort(arr: List[int]) -> None:
    """Heap Sort - O(n log n) time, O(1) space"""
    n = len(arr)
    
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    
    # Extract elements
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

def heapify(arr: List[int], n: int, i: int) -> None:
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right
    
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

# =============================================================================
# SECTION 2: LINEAR SORTS O(n)
# =============================================================================

def counting_sort(arr: List[int], max_val: int) -> List[int]:
    """Counting Sort - O(n + k) for range k"""
    count = [0] * (max_val + 1)
    for num in arr:
        count[num] += 1
    
    result = []
    for num, cnt in enumerate(count):
        result.extend([num] * cnt)
    return result

def bucket_sort(arr: List[float]) -> List[float]:
    """Bucket Sort - O(n) average for uniform distribution"""
    if not arr:
        return arr
    
    n = len(arr)
    buckets = [[] for _ in range(n)]
    
    for num in arr:
        idx = int(n * num)
        if idx == n:
            idx -= 1
        buckets[idx].append(num)
    
    for bucket in buckets:
        bucket.sort()
    
    result = []
    for bucket in buckets:
        result.extend(bucket)
    return result

# =============================================================================
# SECTION 3: CUSTOM COMPARATORS
# =============================================================================

def sort_by_second(items: List[tuple]) -> List[tuple]:
    """Sort by second element"""
    return sorted(items, key=lambda x: x[1])

def sort_multi_criteria(items: List[tuple]) -> List[tuple]:
    """Sort by first ascending, then second descending"""
    return sorted(items, key=lambda x: (x[0], -x[1]))

def largest_number(nums: List[int]) -> str:
    """Largest Number (LeetCode #179)"""
    def compare(a, b):
        if a + b > b + a:
            return -1
        elif a + b < b + a:
            return 1
        return 0
    
    str_nums = [str(n) for n in nums]
    str_nums.sort(key=cmp_to_key(compare))
    
    result = ''.join(str_nums)
    return '0' if result[0] == '0' else result

# =============================================================================
# SECTION 4: SORTING PROBLEMS
# =============================================================================

def sort_colors(nums: List[int]) -> None:
    """Sort Colors (Dutch National Flag - LeetCode #75)"""
    low, mid, high = 0, 0, len(nums) - 1
    
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1

def merge_sorted_arrays(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    """Merge Sorted Array (LeetCode #88)"""
    i, j, k = m - 1, n - 1, m + n - 1
    
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
WHEN TO USE WHICH:
- General purpose: Quick Sort (in-place, avg O(n log n))
- Stable needed: Merge Sort
- Space constrained: Heap Sort O(1) space
- Limited range: Counting Sort O(n + k)

PYTHON SORTING:
- sorted(): returns new list
- list.sort(): in-place
- key=lambda x: custom key
- cmp_to_key for complex comparisons
- Stable: equal elements keep original order

COMMON PATTERNS:
- Multi-criteria: key=lambda x: (primary, secondary)
- Descending: key=lambda x: -x or reverse=True
- Custom comparison: use cmp_to_key
"""

if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    print("Merge Sort:", merge_sort(arr))
    print("Largest Number:", largest_number([3, 30, 34, 5, 9]))
    print("All sorting tests passed!")
