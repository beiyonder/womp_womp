"""
Python Essentials for DSA & ML
==============================
Comprehensive review of Python fundamentals critical for solving DSA problems
and implementing ML algorithms.

Topics Covered:
- Data types and their complexities
- List/Dict/Set comprehensions
- Generators and iterators
- Lambda functions and functional programming
- Collections module (Counter, defaultdict, deque)
- Itertools and functools essentials
- String manipulation techniques
- Bit manipulation basics

Author: Study Material for Interview Preparation
"""

# =============================================================================
# SECTION 1: DATA TYPES AND THEIR TIME COMPLEXITIES
# =============================================================================

"""
Python Built-in Data Types and Operations Complexity:

LIST (Dynamic Array):
- Access by index: O(1)
- Append: O(1) amortized
- Insert at position: O(n)
- Delete by index: O(n)
- Search (in): O(n)
- Slice: O(k) where k is slice size
- Sort: O(n log n)

DICTIONARY (Hash Table):
- Access/Insert/Delete: O(1) average, O(n) worst
- Search key: O(1) average
- Iteration: O(n)

SET (Hash Set):
- Add/Remove/Check: O(1) average
- Union/Intersection: O(len(s) + len(t))

STRING (Immutable):
- Access by index: O(1)
- Concatenation: O(n) - creates new string!
- Slice: O(k)
- Search substring: O(n*m)

TUPLE (Immutable Array):
- Same as list but immutable
- Hashable (can be dict key/set element)
"""

# Example: Understanding list operations
def list_operations_demo():
    """Demonstrate list operations and their costs."""
    nums = [1, 2, 3, 4, 5]
    
    # O(1) operations
    nums.append(6)           # Append at end
    last = nums[-1]          # Access by index
    nums.pop()               # Remove from end
    
    # O(n) operations
    nums.insert(0, 0)        # Insert at beginning - shifts all elements
    nums.pop(0)              # Remove from beginning - shifts all elements
    exists = 3 in nums       # Linear search
    
    # O(n log n) operations
    nums.sort()              # In-place sort
    sorted_nums = sorted(nums)  # Creates new sorted list
    
    return nums

# =============================================================================
# SECTION 2: COMPREHENSIONS - THE PYTHONIC WAY
# =============================================================================

"""
Comprehensions are faster than equivalent loops because:
1. They're optimized at the bytecode level
2. Avoid function call overhead of append()
3. More memory efficient for generators
"""

def comprehension_examples():
    """Master list, dict, and set comprehensions."""
    
    # LIST COMPREHENSION
    # Basic: [expression for item in iterable if condition]
    squares = [x**2 for x in range(10)]
    evens = [x for x in range(20) if x % 2 == 0]
    
    # Nested comprehension (matrix operations)
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened = [num for row in matrix for num in row]  # [1,2,3,4,5,6,7,8,9]
    transposed = [[row[i] for row in matrix] for i in range(3)]
    
    # DICT COMPREHENSION
    # {key_expr: value_expr for item in iterable if condition}
    squares_dict = {x: x**2 for x in range(5)}  # {0:0, 1:1, 2:4, 3:9, 4:16}
    
    # Inverting a dictionary
    original = {'a': 1, 'b': 2, 'c': 3}
    inverted = {v: k for k, v in original.items()}  # {1:'a', 2:'b', 3:'c'}
    
    # SET COMPREHENSION
    unique_lengths = {len(word) for word in ['hello', 'world', 'python']}
    
    # GENERATOR EXPRESSION (memory efficient)
    # Use () instead of []
    sum_squares = sum(x**2 for x in range(1000000))  # Doesn't create list!
    
    return squares, squares_dict, unique_lengths


# =============================================================================
# SECTION 3: GENERATORS AND ITERATORS
# =============================================================================

"""
Generators are memory-efficient for large datasets:
- Generate values on-the-fly (lazy evaluation)
- Can represent infinite sequences
- Use yield instead of return
"""

def fibonacci_generator(limit):
    """Generate Fibonacci numbers up to limit."""
    a, b = 0, 1
    while a < limit:
        yield a 
        a, b = b, a + b

def infinite_counter(start=0):
    """Infinite sequence generator."""
    n = start
    while True:
        yield n
        n += 1

# Generator for reading large files line by line
def read_large_file(file_path):
    """Memory-efficient file reading."""
    with open(file_path, 'r') as f:
        for line in f:
            yield line.strip()

# Generator pipeline pattern (very useful for data processing)
def pipeline_example():
    """Chain generators for efficient data processing."""
    numbers = range(1000000)
    
    # Each step is a generator - no intermediate lists created
    squared = (x**2 for x in numbers)
    filtered = (x for x in squared if x % 2 == 0)
    limited = (x for i, x in enumerate(filtered) if i < 10)
    
    return list(limited)


# =============================================================================
# SECTION 4: LAMBDA AND FUNCTIONAL PROGRAMMING
# =============================================================================

"""
Lambda functions and functional programming tools:
- lambda: Anonymous functions
- map(): Apply function to all items
- filter(): Filter items based on condition
- reduce(): Reduce sequence to single value
"""

from functools import reduce

def functional_programming_demo():
    """Demonstrate functional programming patterns."""
    
    # LAMBDA FUNCTIONS
    # lambda arguments: expression
    square = lambda x: x ** 2
    add = lambda x, y: x + y
    
    # SORTING WITH LAMBDA (very common in interviews!)
    points = [(1, 5), (3, 2), (2, 8)]
    
    # Sort by second element
    sorted_by_y = sorted(points, key=lambda p: p[1])  # [(3,2), (1,5), (2,8)]
    
    # Sort by distance from origin   
    sorted_by_dist = sorted(points, key=lambda p: p[0]**2 + p[1]**2)
    desc_sorted_by_dist = sorted(points, key = lambda p: p[0]**2 + p[1]**2, reverse = True)

    # Multiple criteria: sort by x, then by y
    sorted_multi = sorted(points, key=lambda p: (p[0], p[1]))
    
    # MAP: Apply function to all elements
    nums = [1, 2, 3, 4, 5]
    squared = list(map(lambda x: x**2, nums))  # [1, 4, 9, 16, 25]
    
    # FILTER: Keep elements that satisfy condition
    evens = list(filter(lambda x: x % 2 == 0, nums))  # [2, 4]
    
    # REDUCE: Reduce to single value
    product = reduce(lambda x, y: x * y, nums)  # 120
    
    # COMBINING (find max squared even number)
    result = reduce(
        lambda x, y: max(x, y),
        map(lambda x: x**2, filter(lambda x: x % 2 == 0, nums))
    )
    
    return result


# =============================================================================
# SECTION 5: COLLECTIONS MODULE - ESSENTIAL FOR DSA
# =============================================================================

from collections import Counter, defaultdict, deque, OrderedDict, namedtuple

def collections_module_demo():
    """Master the collections module for interview problems."""
    
    # COUNTER - Count occurrences (very common!)
    text = "abracadabra"
    char_count = Counter(text)  # Counter({'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1})
    
    # Most common elements
    top_2 = char_count.most_common(2)  # [('a', 5), ('b', 2)]
    
    # Counter arithmetic
    c1 = Counter(['a', 'b', 'b'])
    c2 = Counter(['b', 'c', 'c'])
    combined = c1 + c2  # Counter({'b': 3, 'c': 2, 'a': 1})
    
    # Check if anagram using Counter
    def is_anagram(s1, s2):
        return Counter(s1) == Counter(s2)
    
    # DEFAULTDICT - Dict with default values
    # Avoids KeyError, cleaner code
    graph = defaultdict(list)  # Default value is empty list
    edges = [(1, 2), (1, 3), (2, 3)]
    for u, v in edges:
        graph[u].append(v)  # No need to check if key exists
        graph[v].append(u)
    
    # defaultdict(int) for counting
    word_count = defaultdict(int)
    
    for word in ['hello', 'world', 'hello']:
        word_count[word] += 1  # Auto-initializes to 0
    
    # defaultdict(set) for grouping
    groups = defaultdict(set)
    items = [('fruit', 'apple'), ('fruit', 'banana'), ('veg', 'carrot')]
    for category, item in items:
        groups[category].add(item)
    
    # DEQUE - Double-ended queue (O(1) operations at both ends)
    dq = deque([1, 2, 3])
    dq.appendleft(0)    # O(1) - add to left
    dq.append(4)        # O(1) - add to right
    dq.popleft()        # O(1) - remove from left
    dq.pop()            # O(1) - remove from right
    dq.rotate(1)        # Rotate right by 1
    
    # Deque with maxlen (sliding window!)
    sliding_window = deque(maxlen=3)
    for i in range(5):
        sliding_window.append(i)  # Automatically removes oldest
    # deque([2, 3, 4])
    
    return char_count, dict(graph)


# =============================================================================
# SECTION 6: ITERTOOLS - COMBINATORIAL PATTERNS
# =============================================================================

import itertools

def itertools_essentials():
    """Essential itertools for combinatorial problems."""
    
    # PERMUTATIONS - All orderings
    perms = list(itertools.permutations([1, 2, 3]))
    # [(1,2,3), (1,3,2), (2,1,3), (2,3,1), (3,1,2), (3,2,1)]
    
    perms_2 = list(itertools.permutations([1, 2, 3], 2))  # Pick 2
    # [(1,2), (1,3), (2,1), (2,3), (3,1), (3,2)]
    
    # COMBINATIONS - Unordered selections (no repetition)
    combs = list(itertools.combinations([1, 2, 3], 2))
    # [(1,2), (1,3), (2,3)]
    
    # COMBINATIONS WITH REPLACEMENT
    combs_rep = list(itertools.combinations_with_replacement([1, 2, 3], 2))
    # [(1,1), (1,2), (1,3), (2,2), (2,3), (3,3)]
    
    # PRODUCT - Cartesian product
    prod = list(itertools.product([1, 2], ['a', 'b']))
    # [(1,'a'), (1,'b'), (2,'a'), (2,'b')]
    
    # Repeat argument (useful for generating all n-bit combinations)
    binary = list(itertools.product([0, 1], repeat=3))
    # All 3-bit combinations: (0,0,0), (0,0,1), ..., (1,1,1)
    
    # GROUPBY - Group consecutive elements
    data = [('a', 1), ('a', 2), ('b', 3), ('b', 4)]
    grouped = {k: list(g) for k, g in itertools.groupby(data, key=lambda x: x[0])}
    
    # CHAIN - Flatten multiple iterables
    flattened = list(itertools.chain([1, 2], [3, 4], [5]))  # [1,2,3,4,5]
    
    # ACCUMULATE - Running totals
    running_sum = list(itertools.accumulate([1, 2, 3, 4]))  # [1, 3, 6, 10]
    running_max = list(itertools.accumulate([3, 1, 4, 1, 5], max))  # [3,3,4,4,5]
    
    # ZIP_LONGEST - Zip with different lengths
    zipped = list(itertools.zip_longest([1, 2, 3], [4, 5], fillvalue=0))
    # [(1,4), (2,5), (3,0)]
    
    return perms, combs


# =============================================================================
# SECTION 7: FUNCTOOLS - ADVANCED PATTERNS
# =============================================================================

from functools import lru_cache, cache, partial, cmp_to_key

def functools_essentials():
    """Essential functools for optimization."""
    
    # LRU_CACHE - Memoization (CRITICAL for DP problems!)
    @lru_cache(maxsize=None)
    def fibonacci(n):
        if n < 2:
            return n
        return fibonacci(n-1) + fibonacci(n-2)
    
    # @cache is simpler (Python 3.9+)
    @cache
    def factorial(n):
        if n <= 1:
            return 1
        return n * factorial(n - 1)
    
    # PARTIAL - Fix some arguments
    def power(base, exponent):
        return base ** exponent
    
    square = partial(power, exponent=2)
    cube = partial(power, exponent=3)
    
    # CMP_TO_KEY - Custom comparator for sorting
    # Used when you need complex comparison logic
    def compare_strings(s1, s2):
        """Compare for largest number formation."""
        if s1 + s2 > s2 + s1:
            return -1
        elif s1 + s2 < s2 + s1:
            return 1
        return 0
    
    nums = ['3', '30', '34', '5', '9']
    # Sort to form largest number: 9534330
    sorted_nums = sorted(nums, key=cmp_to_key(compare_strings))
    
    return fibonacci(50), factorial(10)


# =============================================================================
# SECTION 8: STRING MANIPULATION
# =============================================================================

def string_manipulation_essentials():
    """String operations commonly needed in interviews."""
    
    s = "Hello, World!"
    
    # BASIC OPERATIONS
    lower = s.lower()
    upper = s.upper()
    stripped = "  hello  ".strip()
    
    # SPLITTING AND JOINING
    words = s.split(", ")           # ['Hello', 'World!']
    joined = "-".join(words)        # 'Hello-World!'
    
    # EFFICIENT STRING BUILDING (avoid concatenation in loops!)
    # BAD: O(n²) due to string immutability
    # result = ""
    # for char in chars:
    #     result += char
    
    # GOOD: O(n)
    chars = ['H', 'e', 'l', 'l', 'o']
    result = ''.join(chars)
    
    # Or use list as buffer
    buffer = []
    for i in range(5):
        buffer.append(str(i))
    result = ''.join(buffer)
    
    # CHARACTER OPERATIONS
    char = 'a'
    ascii_val = ord(char)           # 97
    char_back = chr(97)             # 'a'
    
    # Character math (very useful!)
    index = ord('c') - ord('a')     # 2 (0-indexed position)
    next_char = chr(ord('a') + 5)   # 'f'
    
    # CHECKING PROPERTIES
    is_alpha = "hello".isalpha()
    is_digit = "123".isdigit()
    is_alnum = "hello123".isalnum()
    
    # FIND AND REPLACE
    pos = s.find("World")           # 7 (returns -1 if not found)
    count = "ababa".count("aba")    # 1 (non-overlapping)
    replaced = s.replace("World", "Python")
    
    # CHECK PREFIX/SUFFIX
    starts = s.startswith("Hello")
    ends = s.endswith("!")
    
    # REVERSING A STRING
    reversed_s = s[::-1]
    
    return result, reversed_s


# =============================================================================
# SECTION 9: BIT MANIPULATION BASICS
# =============================================================================

def bit_manipulation_essentials():
    """Bit manipulation techniques for optimization."""
    
    # BASIC OPERATORS
    a, b = 5, 3  # 5 = 101, 3 = 011
    
    and_result = a & b   # 1 (001) - both bits set
    or_result = a | b    # 7 (111) - either bit set
    xor_result = a ^ b   # 6 (110) - exactly one bit set
    not_result = ~a      # -6 (inverts all bits)
    left_shift = a << 1  # 10 (1010) - multiply by 2
    right_shift = a >> 1 # 2 (10) - divide by 2
    
    # COMMON PATTERNS
    
    # Check if even
    is_even = (a & 1) == 0
    
    # Check if power of 2
    def is_power_of_2(n):
        return n > 0 and (n & (n - 1)) == 0
    
    # Get ith bit
    def get_bit(n, i):
        return (n >> i) & 1
    
    # Set ith bit
    def set_bit(n, i):
        return n | (1 << i)
    
    # Clear ith bit
    def clear_bit(n, i):
        return n & ~(1 << i)
    
    # Toggle ith bit
    def toggle_bit(n, i):
        return n ^ (1 << i)
    
    # Count set bits (Kernighan's algorithm)
    def count_set_bits(n):
        count = 0
        while n:
            n &= (n - 1)  # Removes rightmost set bit
            count += 1
        return count
    
    # XOR properties (very useful!)
    # a ^ a = 0
    # a ^ 0 = a
    # a ^ b ^ a = b (find single number in array)
    
    def find_single_number(nums):
        """Find number that appears once when others appear twice."""
        result = 0
        for num in nums:
            result ^= num
        return result
    
    return find_single_number([4, 1, 2, 1, 2])  # Returns 4


# =============================================================================
# SECTION 10: PYTHON TRICKS AND TIPS
# =============================================================================

def python_tricks():
    """Useful Python tricks for interviews."""
    
    # MULTIPLE ASSIGNMENT
    a, b = b, a  # Swap without temp variable
    
    # UNPACKING
    first, *middle, last = [1, 2, 3, 4, 5]  # first=1, middle=[2,3,4], last=5
    
    # WALRUS OPERATOR (Python 3.8+)
    # Assign and use in same expression
    data = [1, 2, 3, 4, 5]
    if (n := len(data)) > 3:
        print(f"List has {n} elements")
    
    # CHAINED COMPARISONS
    x = 5
    is_valid = 1 < x < 10  # Same as: 1 < x and x < 10
    
    # ANY and ALL
    nums = [1, 2, 3, 4, 5]
    has_even = any(x % 2 == 0 for x in nums)
    all_positive = all(x > 0 for x in nums)
    
    # ENUMERATE with start index
    for idx, val in enumerate(['a', 'b', 'c'], start=1):
        print(f"{idx}: {val}")  # 1: a, 2: b, 3: c
    
    # ZIP for parallel iteration
    names = ['Alice', 'Bob']
    scores = [95, 87]
    for name, score in zip(names, scores):
        print(f"{name}: {score}")
    
    # DICTIONARY: get with default
    d = {'a': 1}
    value = d.get('b', 0)  # Returns 0 if key not found
    
    # DICTIONARY: setdefault (get or set and return)
    d.setdefault('b', []).append(1)
    
    # INFINITY
    pos_inf = float('inf')
    neg_inf = float('-inf')
    
    # INT bounds (Python has arbitrary precision!)
    import sys
    max_safe = sys.maxsize  # Largest int for indexing
    
    return True


# =============================================================================
# SECTION 11: PRACTICE PROBLEMS
# =============================================================================

"""
PROBLEM 1: Two Sum (LeetCode #1)
Given an array of integers nums and an integer target, return indices of two
numbers that add up to target.
"""
def two_sum(nums, target):
    """O(n) time, O(n) space using hash map."""
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

"""
PROBLEM 2: Valid Anagram (LeetCode #242)
Given two strings s and t, return true if t is an anagram of s.
"""
def is_valid_anagram(s, t):
    """O(n) time, O(1) space (26 chars)."""
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)

"""
PROBLEM 3: Group Anagrams (LeetCode #49)
Given an array of strings, group anagrams together.
"""
def group_anagrams(strs):
    """O(n * k log k) where k is max string length."""
    groups = defaultdict(list)
    for s in strs:
        key = tuple(sorted(s))  # Sorted chars as key
        groups[key].append(s)
    return list(groups.values())

"""
PROBLEM 4: Find Single Number (LeetCode #136)
Every element appears twice except for one. Find that one.
"""
def single_number(nums):
    """O(n) time, O(1) space using XOR."""
    result = 0
    for num in nums:
        result ^= num
    return result


# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
QUICK REVISION NOTES:

1. LIST vs DEQUE:
   - Use list when mostly accessing by index
   - Use deque when need O(1) operations at both ends

2. DICT vs DEFAULTDICT vs COUNTER:
   - dict: Basic key-value storage
   - defaultdict: When you need default values (graphs, grouping)
   - Counter: When counting occurrences

3. COMPREHENSIONS:
   - Prefer over loops for simple transformations
   - Use generator expressions for large data

4. STRING BUILDING:
   - NEVER concatenate in loops
   - Use ''.join(list) or list buffer

5. SORTING:
   - key=lambda x: (primary, secondary) for multi-criteria
   - Use cmp_to_key for complex comparisons

6. MEMOIZATION:
   - @lru_cache(maxsize=None) for recursive DP
   - Clear cache with func.cache_clear()

7. BIT TRICKS:
   - n & (n-1): Remove rightmost set bit
   - n & 1: Check odd/even
   - a ^ a = 0: Cancel out duplicates

8. COMMON PATTERNS:
   - Hash map for O(n) lookup
   - Counter for frequency problems
   - defaultdict(list) for graphs
   - deque for BFS
"""

if __name__ == "__main__":
    # Run demos
    print("List operations:", list_operations_demo())
    print("Two Sum:", two_sum([2, 7, 11, 15], 9))
    print("Group Anagrams:", group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    print("Single Number:", single_number([4, 1, 2, 1, 2]))
    print("\nAll demos completed successfully!")
