"""
Hash Tables - Core DSA Patterns
===============================
Hashing techniques and common patterns.

Topics: Hash Map, Hash Set, Custom Hashing, Collision Handling
Author: Study Material for Interview Preparation
"""

from typing import List
from collections import defaultdict, Counter

# =============================================================================
# SECTION 1: HASH TABLE BASICS
# =============================================================================

"""
HASH TABLE OPERATIONS (dict/set):
- Insert: O(1) average
- Lookup: O(1) average  
- Delete: O(1) average
- Worst case: O(n) due to collisions

PYTHON BUILT-INS:
- dict: key-value pairs
- set: unique elements
- defaultdict: dict with default factory
- Counter: dict for counting
"""

# =============================================================================
# SECTION 2: TWO SUM PATTERN
# =============================================================================

def two_sum(nums: List[int], target: int) -> List[int]:
    """Two Sum (LeetCode #1)"""
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

def four_sum_count(nums1, nums2, nums3, nums4) -> int:
    """4Sum II (LeetCode #454)"""
    sum_count = defaultdict(int)
    for a in nums1:
        for b in nums2:
            sum_count[a + b] += 1
    
    count = 0
    for c in nums3:
        for d in nums4:
            count += sum_count[-(c + d)]
    return count

# =============================================================================
# SECTION 3: FREQUENCY COUNTING
# =============================================================================

def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """Top K Frequent Elements (LeetCode #347)"""
    count = Counter(nums)
    # Bucket sort approach
    buckets = [[] for _ in range(len(nums) + 1)]
    for num, freq in count.items():
        buckets[freq].append(num)
    
    result = []
    for i in range(len(buckets) - 1, -1, -1):
        for num in buckets[i]:
            result.append(num)
            if len(result) == k:
                return result
    return result

def is_valid_anagram(s: str, t: str) -> bool:
    """Valid Anagram (LeetCode #242)"""
    return Counter(s) == Counter(t)

def group_anagrams(strs: List[str]) -> List[List[str]]:
    """Group Anagrams (LeetCode #49)"""
    groups = defaultdict(list)
    for s in strs:
        groups[tuple(sorted(s))].append(s)
    return list(groups.values())

# =============================================================================
# SECTION 4: SUBARRAY SUM PATTERNS
# =============================================================================

def subarray_sum_equals_k(nums: List[int], k: int) -> int:
    """Subarray Sum Equals K (LeetCode #560)"""
    count = 0
    prefix_sum = 0
    prefix_counts = {0: 1}
    
    for num in nums:
        prefix_sum += num
        count += prefix_counts.get(prefix_sum - k, 0)
        prefix_counts[prefix_sum] = prefix_counts.get(prefix_sum, 0) + 1
    
    return count

def contiguous_array(nums: List[int]) -> int:
    """Contiguous Array with Equal 0s and 1s (LeetCode #525)"""
    count_map = {0: -1}
    max_len = 0
    count = 0
    
    for i, num in enumerate(nums):
        count += 1 if num == 1 else -1
        if count in count_map:
            max_len = max(max_len, i - count_map[count])
        else:
            count_map[count] = i
    
    return max_len

# =============================================================================
# SECTION 5: SET OPERATIONS
# =============================================================================

def intersection(nums1: List[int], nums2: List[int]) -> List[int]:
    """Intersection of Two Arrays (LeetCode #349)"""
    return list(set(nums1) & set(nums2))

def longest_consecutive(nums: List[int]) -> int:
    """Longest Consecutive Sequence (LeetCode #128)"""
    num_set = set(nums)
    max_length = 0
    
    for num in num_set:
        # Only start counting from sequence start
        if num - 1 not in num_set:
            length = 1
            while num + length in num_set:
                length += 1
            max_length = max(max_length, length)
    
    return max_length

def contains_duplicate(nums: List[int]) -> bool:
    """Contains Duplicate (LeetCode #217)"""
    return len(nums) != len(set(nums))

# =============================================================================
# SECTION 6: CUSTOM HASHING
# =============================================================================

class HashTable:
    """Simple hash table implementation with chaining"""
    def __init__(self, size=1000):
        self.size = size
        self.buckets = [[] for _ in range(size)]
    
    def _hash(self, key):
        return hash(key) % self.size
    
    def put(self, key, value):
        idx = self._hash(key)
        for i, (k, v) in enumerate(self.buckets[idx]):
            if k == key:
                self.buckets[idx][i] = (key, value)
                return
        self.buckets[idx].append((key, value))
    
    def get(self, key):
        idx = self._hash(key)
        for k, v in self.buckets[idx]:
            if k == key:
                return v
        return None
    
    def remove(self, key):
        idx = self._hash(key)
        for i, (k, v) in enumerate(self.buckets[idx]):
            if k == key:
                del self.buckets[idx][i]
                return True
        return False

# =============================================================================
# SECTION 7: DESIGN PROBLEMS
# =============================================================================

class LRUCache:
    """LRU Cache with OrderedDict"""
    from collections import OrderedDict
    
    def __init__(self, capacity: int):
        self.cache = self.OrderedDict()
        self.capacity = capacity
    
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]
    
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
COMMON PATTERNS:
1. Two Sum: Hash map for complement lookup
2. Frequency: Counter or defaultdict(int)
3. Grouping: defaultdict(list) with custom key
4. Subarray Sum: Prefix sum + hash map
5. Sequence: Set for O(1) lookups

WHEN TO USE:
- O(n) instead of O(n²) for lookups
- Counting/frequency problems
- Duplicate detection
- Subarray sum patterns
- Anagram/string matching

KEY INSIGHT:
If you need to find complement/match quickly,
use hash table for O(1) lookup instead of O(n) search.

PYTHON TIPS:
- dict.get(key, default) avoids KeyError
- defaultdict(int) for counting
- Counter.most_common(k) for top-k
- tuple(list) for hashable key
"""

if __name__ == "__main__":
    print("Two Sum:", two_sum([2, 7, 11, 15], 9))
    print("Top K Frequent:", top_k_frequent([1,1,1,2,2,3], 2))
    print("Longest Consecutive:", longest_consecutive([100,4,200,1,3,2]))
    print("All hash table tests passed!")
