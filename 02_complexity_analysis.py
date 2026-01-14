"""
Complexity Analysis - Big O Notation
====================================
Understanding time and space complexity for algorithm analysis.
Critical for evaluating and comparing solutions in interviews.

Topics Covered:
- Big O, Omega, Theta notation
- Common complexities with examples
- Analyzing loops and recursion
- Space complexity considerations
- Amortized analysis
- Master theorem basics

Author: Study Material for Interview Preparation
"""

# =============================================================================
# SECTION 1: UNDERSTANDING BIG O NOTATION
# =============================================================================

"""
BIG O NOTATION - Upper Bound (Worst Case)
- Describes how runtime/space grows as input grows
- Ignores constants and lower-order terms
- Focus on the dominant term

NOTATION TYPES:
- O (Big O): Upper bound - worst case
- Ω (Omega): Lower bound - best case
- Θ (Theta): Tight bound - exact growth rate

COMMON COMPLEXITIES (from fastest to slowest):
O(1)        - Constant
O(log n)    - Logarithmic
O(n)        - Linear
O(n log n)  - Linearithmic
O(n²)       - Quadratic
O(n³)       - Cubic
O(2ⁿ)       - Exponential
O(n!)       - Factorial

PRACTICAL LIMITS (roughly, in competitive programming):
- O(n) can handle n ≈ 10^8
- O(n log n) can handle n ≈ 10^6
- O(n²) can handle n ≈ 10^4
- O(n³) can handle n ≈ 500
- O(2ⁿ) can handle n ≈ 25
- O(n!) can handle n ≈ 11
"""

# =============================================================================
# SECTION 2: O(1) - CONSTANT TIME
# =============================================================================

def constant_time_examples():
    """
    O(1) - Same time regardless of input size.
    
    Examples:
    - Array access by index
    - Hash table lookup
    - Stack push/pop
    - Arithmetic operations
    """
    
    # Array access - O(1)
    arr = [1, 2, 3, 4, 5]
    first = arr[0]
    last = arr[-1]
    
    # Dictionary operations - O(1) average
    d = {'a': 1, 'b': 2}
    value = d.get('a')
    d['c'] = 3
    
    # Set operations - O(1) average
    s = {1, 2, 3}
    exists = 2 in s
    
    # Swap - O(1)
    a, b = 5, 10
    a, b = b, a
    
    # Mathematical operations - O(1)
    def is_even(n):
        return n % 2 == 0
    
    return True


# =============================================================================
# SECTION 3: O(log n) - LOGARITHMIC TIME
# =============================================================================

def logarithmic_time_examples():
    """
    O(log n) - Input is halved each step.
    
    Examples:
    - Binary search
    - BST operations (balanced)
    - Exponentiation by squaring
    - Finding number of digits
    """
    
    # Binary Search - O(log n)
    def binary_search(arr, target):
        left, right = 0, len(arr) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return -1
    
    # Exponentiation by squaring - O(log n)
    def power(base, exp):
        """Calculate base^exp efficiently."""
        result = 1
        while exp > 0:
            if exp % 2 == 1:
                result *= base
            base *= base
            exp //= 2
        return result
    
    # Count digits - O(log n)
    def count_digits(n):
        """Number of digits = floor(log10(n)) + 1"""
        if n == 0:
            return 1
        count = 0
        while n:
            n //= 10
            count += 1
        return count
    
    # Why is it O(log n)?
    # For n = 1000: log₂(1000) ≈ 10 iterations
    # For n = 1000000: log₂(1000000) ≈ 20 iterations
    # Doubling input only adds one iteration!
    
    return binary_search([1, 2, 3, 4, 5], 3)


# =============================================================================
# SECTION 4: O(n) - LINEAR TIME
# =============================================================================

def linear_time_examples():
    """
    O(n) - Visit each element once.
    
    Examples:
    - Single loop through array
    - Linear search
    - Finding min/max
    - Counting elements
    """
    
    # Linear search - O(n)
    def linear_search(arr, target):
        for i, val in enumerate(arr):
            if val == target:
                return i
        return -1
    
    # Find maximum - O(n)
    def find_max(arr):
        max_val = arr[0]
        for val in arr:
            if val > max_val:
                max_val = val
        return max_val
    
    # Sum of array - O(n)
    def array_sum(arr):
        total = 0
        for val in arr:
            total += val
        return total
    
    # Two pointer technique - still O(n)
    def two_sum_sorted(arr, target):
        """Find pairs that sum to target in sorted array."""
        left, right = 0, len(arr) - 1
        while left < right:
            current_sum = arr[left] + arr[right]
            if current_sum == target:
                return [left, right]
            elif current_sum < target:
                left += 1
            else:
                right -= 1
        return []
    
    # Multiple O(n) passes still O(n)
    def example_multiple_passes(arr):
        # Pass 1: O(n)
        total = sum(arr)
        # Pass 2: O(n)
        max_val = max(arr)
        # Pass 3: O(n)
        min_val = min(arr)
        # Total: O(n) + O(n) + O(n) = O(3n) = O(n)
        return total, max_val, min_val
    
    return True


# =============================================================================
# SECTION 5: O(n log n) - LINEARITHMIC TIME
# =============================================================================

def linearithmic_time_examples():
    """
    O(n log n) - Efficient sorting and divide-and-conquer.
    
    Examples:
    - Merge sort, Quick sort, Heap sort
    - Building a balanced BST
    - Closest pair of points
    """
    
    # Merge Sort - O(n log n)
    def merge_sort(arr):
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = merge_sort(arr[:mid])    # T(n/2)
        right = merge_sort(arr[mid:])   # T(n/2)
        
        return merge(left, right)       # O(n) merge
    
    def merge(left, right):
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
    
    # Why O(n log n)?
    # - log n levels of recursion (halving each time)
    # - O(n) work at each level (merge step)
    # - Total: O(n) × O(log n) = O(n log n)
    
    # Sort then process pattern - O(n log n)
    def find_pairs_with_diff(arr, k):
        """Find all pairs with difference k."""
        arr.sort()  # O(n log n)
        pairs = []
        for i, val in enumerate(arr):  # O(n)
            # Binary search for val + k
            target = val + k
            # Would use binary search here
        return pairs  # Total: O(n log n)
    
    return merge_sort([3, 1, 4, 1, 5, 9, 2, 6])


# =============================================================================
# SECTION 6: O(n²) - QUADRATIC TIME
# =============================================================================

def quadratic_time_examples():
    """
    O(n²) - Nested loops over the same collection.
    
    Examples:
    - Bubble sort, Selection sort, Insertion sort
    - Comparing all pairs
    - Simple matrix operations
    """
    
    # Bubble Sort - O(n²)
    def bubble_sort(arr):
        n = len(arr)
        for i in range(n):          # O(n)
            for j in range(n - 1):  # O(n)
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr
    
    # Selection Sort - O(n²)
    def selection_sort(arr):
        n = len(arr)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
        return arr
    
    # Find all pairs - O(n²)
    def all_pairs_sum(arr):
        """Find all pairs and their sums."""
        n = len(arr)
        result = []
        for i in range(n):
            for j in range(i + 1, n):
                result.append((arr[i], arr[j], arr[i] + arr[j]))
        return result
    
    # Time analysis:
    # n + (n-1) + (n-2) + ... + 1 = n(n+1)/2 = O(n²)
    
    return True


# =============================================================================
# SECTION 7: O(2ⁿ) - EXPONENTIAL TIME
# =============================================================================

def exponential_time_examples():
    """
    O(2ⁿ) - Doubles with each additional element.
    
    Examples:
    - Generating all subsets
    - Naive Fibonacci
    - Recursive without memoization
    """
    
    # Naive Fibonacci - O(2ⁿ)
    def fib_naive(n):
        """Each call creates 2 more calls."""
        if n <= 1:
            return n
        return fib_naive(n - 1) + fib_naive(n - 2)
    
    # Generate all subsets - O(2ⁿ)
    def generate_subsets(nums):
        """There are 2ⁿ subsets of n elements."""
        result = []
        
        def backtrack(index, current):
            if index == len(nums):
                result.append(current[:])
                return
            
            # Include current element
            current.append(nums[index])
            backtrack(index + 1, current)
            
            # Exclude current element
            current.pop()
            backtrack(index + 1, current)
        
        backtrack(0, [])
        return result
    
    # Why O(2ⁿ)?
    # For each element, we have 2 choices (include/exclude)
    # n elements → 2 × 2 × ... × 2 (n times) = 2ⁿ subsets
    
    # With memoization - O(n) becomes possible!
    from functools import lru_cache
    
    @lru_cache(maxsize=None)
    def fib_memo(n):
        """Memoized - O(n) time, O(n) space."""
        if n <= 1:
            return n
        return fib_memo(n - 1) + fib_memo(n - 2)
    
    return len(generate_subsets([1, 2, 3]))  # 8 subsets


# =============================================================================
# SECTION 8: O(n!) - FACTORIAL TIME
# =============================================================================

def factorial_time_examples():
    """
    O(n!) - Generating all permutations.
    
    Examples:
    - All permutations
    - Traveling Salesman (brute force)
    """
    
    # Generate all permutations - O(n!)
    def generate_permutations(nums):
        """There are n! permutations of n elements."""
        result = []
        
        def backtrack(current, remaining):
            if not remaining:
                result.append(current[:])
                return
            
            for i in range(len(remaining)):
                current.append(remaining[i])
                new_remaining = remaining[:i] + remaining[i+1:]
                backtrack(current, new_remaining)
                current.pop()
        
        backtrack([], nums)
        return result
    
    # Why O(n!)?
    # First position: n choices
    # Second position: n-1 choices
    # ...
    # Last position: 1 choice
    # Total: n × (n-1) × ... × 1 = n!
    
    # Numbers:
    # 5! = 120
    # 10! = 3,628,800
    # 15! = 1,307,674,368,000 (too large!)
    
    return len(generate_permutations([1, 2, 3, 4]))  # 24


# =============================================================================
# SECTION 9: ANALYZING LOOPS
# =============================================================================

def loop_analysis():
    """Understanding how to analyze loop complexity."""
    
    # Simple loop - O(n)
    n = 100
    for i in range(n):
        pass  # O(1) work
    # Total: n × O(1) = O(n)
    
    # Nested loops - O(n²)
    for i in range(n):
        for j in range(n):
            pass
    # Total: n × n × O(1) = O(n²)
    
    # Consecutive loops - O(n)
    for i in range(n):
        pass
    for j in range(n):
        pass
    # Total: O(n) + O(n) = O(2n) = O(n)
    
    # Dependent nested loop - O(n²)
    for i in range(n):
        for j in range(i):  # j goes from 0 to i-1
            pass
    # Total: 0 + 1 + 2 + ... + (n-1) = n(n-1)/2 = O(n²)
    
    # Logarithmic loop - O(log n)
    i = n
    while i > 0:
        i //= 2
    # n → n/2 → n/4 → ... → 1: log₂(n) iterations
    
    # Multiplicative loop - O(log n)
    i = 1
    while i < n:
        i *= 2
    # 1 → 2 → 4 → ... → n: log₂(n) iterations
    
    # Loop with step - O(n/c) = O(n)
    for i in range(0, n, 5):
        pass
    # n/5 iterations = O(n)
    
    # Nested with different bounds - O(n × m)
    m = 50
    for i in range(n):
        for j in range(m):
            pass
    # Total: n × m (be careful, don't assume O(n²)!)
    
    # Tricky: O(n) not O(n²)
    for i in range(n):
        j = i
        while j > 0:
            j //= 2
    # Each inner while: O(log i)
    # Total: Σ log(i) for i=1 to n ≈ O(n log n)
    
    return True


# =============================================================================
# SECTION 10: ANALYZING RECURSION
# =============================================================================

def recursion_analysis():
    """Understanding complexity of recursive functions."""
    
    # Linear recursion - O(n)
    def factorial(n):
        if n <= 1:
            return 1
        return n * factorial(n - 1)
    # n recursive calls, O(1) work each = O(n)
    
    # Binary recursion (without overlap) - O(n)
    def sum_array(arr, lo, hi):
        if lo == hi:
            return arr[lo]
        mid = (lo + hi) // 2
        return sum_array(arr, lo, mid) + sum_array(arr, mid + 1, hi)
    # T(n) = 2T(n/2) + O(1), by Master theorem = O(n)
    
    # Binary recursion (with overlap) - O(2ⁿ)
    def fib_naive(n):
        if n <= 1:
            return n
        return fib_naive(n - 1) + fib_naive(n - 2)
    # T(n) = T(n-1) + T(n-2) + O(1) ≈ O(2ⁿ)
    
    # Multiple recursive calls - varies
    def f(n):
        if n <= 1:
            return 1
        return f(n-1) + f(n-1)  # 2 calls to same size
    # T(n) = 2T(n-1) + O(1)
    # = 2(2T(n-2)) + O(1)
    # = 4T(n-2) + O(1)
    # = 2ⁿ × T(0) = O(2ⁿ)
    
    return True


# =============================================================================
# SECTION 11: MASTER THEOREM
# =============================================================================

"""
MASTER THEOREM
For recurrences of form: T(n) = aT(n/b) + f(n)

Where:
- a ≥ 1: number of subproblems
- b > 1: factor by which input is divided
- f(n): cost of work outside recursive calls

Compare f(n) with n^(log_b(a)):

Case 1: f(n) = O(n^(log_b(a) - ε))
        → T(n) = Θ(n^(log_b(a)))

Case 2: f(n) = Θ(n^(log_b(a)))
        → T(n) = Θ(n^(log_b(a)) × log n)

Case 3: f(n) = Ω(n^(log_b(a) + ε))
        → T(n) = Θ(f(n))

COMMON EXAMPLES:

Binary Search: T(n) = T(n/2) + O(1)
- a=1, b=2, f(n)=O(1), log_b(a)=0
- Case 2: T(n) = Θ(log n)

Merge Sort: T(n) = 2T(n/2) + O(n)
- a=2, b=2, f(n)=O(n), log_b(a)=1
- Case 2: T(n) = Θ(n log n)

Quick Select: T(n) = T(n/2) + O(n)
- a=1, b=2, f(n)=O(n), log_b(a)=0
- Case 3: T(n) = Θ(n)

Strassen's Matrix: T(n) = 7T(n/2) + O(n²)
- a=7, b=2, f(n)=O(n²), log_b(a)≈2.81
- Case 1: T(n) = Θ(n^2.81)
"""


# =============================================================================
# SECTION 12: SPACE COMPLEXITY
# =============================================================================

def space_complexity_examples():
    """Understanding space complexity analysis."""
    
    # O(1) space - constant
    def sum_array(arr):
        total = 0  # Single variable
        for x in arr:
            total += x
        return total
    
    # O(n) space - linear
    def copy_array(arr):
        result = []  # Grows with input
        for x in arr:
            result.append(x)
        return result
    
    # O(n) space - recursion stack
    def factorial(n):
        if n <= 1:
            return 1
        return n * factorial(n - 1)
    # Call stack depth = n
    
    # O(log n) space - balanced recursion
    def binary_search_recursive(arr, target, lo, hi):
        if lo > hi:
            return -1
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            return binary_search_recursive(arr, target, mid + 1, hi)
        else:
            return binary_search_recursive(arr, target, lo, mid - 1)
    # Call stack depth = log n
    
    # O(n²) space - 2D array
    def create_matrix(n):
        return [[0] * n for _ in range(n)]
    
    # Space optimization: In-place algorithms
    def reverse_in_place(arr):
        left, right = 0, len(arr) - 1
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -= 1
        # O(1) space - only using pointers!
    
    return True


# =============================================================================
# SECTION 13: AMORTIZED ANALYSIS
# =============================================================================

"""
AMORTIZED ANALYSIS
Average cost per operation over a sequence of operations.

EXAMPLE: Dynamic Array (Python list)

Append operation costs:
- Usually O(1)
- Sometimes O(n) when resizing

Analysis:
- Array doubles when full
- For n appends:
  - Most are O(1)
  - Resizing at: 1, 2, 4, 8, 16, ..., n
  - Resizing costs: 1 + 2 + 4 + ... + n ≈ 2n
  
Total cost for n operations ≈ n + 2n = 3n
Amortized cost per operation = 3n/n = O(1)

TECHNIQUES:
1. Aggregate Method: Total cost / n operations
2. Accounting Method: Assign "credits" to operations
3. Potential Method: Define potential function

COMMON EXAMPLES:
- List append: O(1) amortized
- Hash table operations: O(1) amortized
- Union-Find with path compression: O(α(n)) amortized
- Splay tree: O(log n) amortized
"""

def amortized_example():
    """Dynamic array growth demonstration."""
    
    class DynamicArray:
        def __init__(self):
            self.capacity = 1
            self.size = 0
            self.arr = [None] * self.capacity
            self.resize_count = 0
        
        def append(self, item):
            if self.size == self.capacity:
                # Need to resize - O(n) operation
                self._resize()
            
            self.arr[self.size] = item
            self.size += 1
        
        def _resize(self):
            self.resize_count += 1
            new_capacity = self.capacity * 2
            new_arr = [None] * new_capacity
            
            for i in range(self.size):
                new_arr[i] = self.arr[i]
            
            self.arr = new_arr
            self.capacity = new_capacity
    
    # Test
    da = DynamicArray()
    for i in range(1000):
        da.append(i)
    
    # Only ~10 resizes for 1000 elements!
    # Resizes at: 1, 2, 4, 8, 16, 32, 64, 128, 256, 512
    return da.resize_count


# =============================================================================
# SECTION 14: COMPLEXITY COMPARISON CHART
# =============================================================================

"""
QUICK REFERENCE CHART

╔═══════════════╦═══════════════╦═══════════════╦═══════════════╗
║  Data Type    ║    Access     ║    Search     ║  Insert/Del   ║
╠═══════════════╬═══════════════╬═══════════════╬═══════════════╣
║  Array        ║     O(1)      ║     O(n)      ║     O(n)      ║
║  Linked List  ║     O(n)      ║     O(n)      ║     O(1)*     ║
║  Stack/Queue  ║     O(n)      ║     O(n)      ║     O(1)      ║
║  Hash Table   ║     N/A       ║     O(1)      ║     O(1)      ║
║  BST (avg)    ║   O(log n)    ║   O(log n)    ║   O(log n)    ║
║  BST (worst)  ║     O(n)      ║     O(n)      ║     O(n)      ║
║  Heap         ║     O(1)**    ║     O(n)      ║   O(log n)    ║
╚═══════════════╩═══════════════╩═══════════════╩═══════════════╝

* With pointer to position
** For min/max only

SORTING ALGORITHMS

╔═══════════════╦═══════════════╦═══════════════╦═══════════════╗
║  Algorithm    ║    Best       ║   Average     ║    Worst      ║
╠═══════════════╬═══════════════╬═══════════════╬═══════════════╣
║  Bubble       ║     O(n)      ║    O(n²)      ║    O(n²)      ║
║  Selection    ║    O(n²)      ║    O(n²)      ║    O(n²)      ║
║  Insertion    ║     O(n)      ║    O(n²)      ║    O(n²)      ║
║  Merge        ║  O(n log n)   ║  O(n log n)   ║  O(n log n)   ║
║  Quick        ║  O(n log n)   ║  O(n log n)   ║    O(n²)      ║
║  Heap         ║  O(n log n)   ║  O(n log n)   ║  O(n log n)   ║
║  Counting     ║   O(n + k)    ║   O(n + k)    ║   O(n + k)    ║
╚═══════════════╩═══════════════╩═══════════════╩═══════════════╝

GRAPH ALGORITHMS

╔═══════════════════════╦═══════════════════════════════════════╗
║  Algorithm            ║           Complexity                  ║
╠═══════════════════════╬═══════════════════════════════════════╣
║  BFS/DFS              ║           O(V + E)                    ║
║  Dijkstra (heap)      ║        O((V + E) log V)               ║
║  Bellman-Ford         ║           O(V × E)                    ║
║  Floyd-Warshall       ║           O(V³)                       ║
║  Topological Sort     ║           O(V + E)                    ║
║  Union-Find           ║       O(α(n)) ≈ O(1)                  ║
╚═══════════════════════╩═══════════════════════════════════════╝
"""


# =============================================================================
# SECTION 15: PRACTICE PROBLEMS
# =============================================================================

"""
PROBLEM 1: Determine Time Complexity

def mystery1(n):
    count = 0
    i = 1
    while i < n:
        j = 0
        while j < n:
            count += 1
            j += 1
        i *= 2
    return count

Answer: O(n log n)
- Outer loop: log n iterations (i doubles each time)
- Inner loop: n iterations
- Total: n × log n
"""

"""
PROBLEM 2: Determine Time Complexity

def mystery2(n):
    count = 0
    for i in range(n):
        for j in range(i, n):
            count += 1
    return count

Answer: O(n²)
- Iterations: n + (n-1) + (n-2) + ... + 1 = n(n+1)/2 = O(n²)
"""

"""
PROBLEM 3: Determine Time Complexity

def mystery3(arr):
    n = len(arr)
    for i in range(n):
        j = i
        while j > 0:
            if arr[j] < arr[j-1]:
                arr[j], arr[j-1] = arr[j-1], arr[j]
            j -= 1
    return arr

Answer: O(n²)
- This is insertion sort
- Worst case: 1 + 2 + ... + (n-1) = O(n²)
"""

def analysis_exercises():
    """Practice analyzing complexity."""
    
    # Exercise 1: What's the complexity?
    def ex1(n):
        count = 0
        i = n
        while i > 0:
            for j in range(i):
                count += 1
            i //= 2
        return count
    # Answer: O(n)
    # Sum: n + n/2 + n/4 + ... + 1 ≈ 2n = O(n)
    
    # Exercise 2: What's the complexity?
    def ex2(n):
        count = 0
        for i in range(n):
            j = 1
            while j <= n:
                count += 1
                j *= 3
        return count
    # Answer: O(n log n)
    # Outer: n, Inner: log₃(n) = O(log n)
    
    # Exercise 3: What's the complexity?
    def ex3(n):
        if n <= 1:
            return 1
        return ex3(n // 2) + ex3(n // 2)
    # Answer: O(n)
    # T(n) = 2T(n/2) + O(1), by Master theorem = O(n)
    
    return True


# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
QUICK REVISION NOTES:

1. IDENTIFYING COMPLEXITY:
   - Count how many times core operation runs
   - Identify the dominant term
   - Drop constants and lower-order terms

2. COMMON PATTERNS:
   - Single loop: O(n)
   - Nested loops: O(n²)
   - Halving each step: O(log n)
   - Tree recursion: O(2ⁿ)

3. RECURSION:
   - Use Master theorem for divide-and-conquer
   - Watch for overlapping subproblems

4. SPACE:
   - Don't forget recursion stack!
   - In-place saves O(n) space

5. INTERVIEW TIPS:
   - Always state assumptions
   - Consider best, average, worst cases
   - Mention if amortized

6. OPTIMIZATION PATH:
   O(n²) → O(n log n) → O(n) → O(log n) → O(1)
   
   Ways to improve:
   - Hash map for O(1) lookup
   - Sorting for O(n log n)
   - Binary search for O(log n)
   - Two pointers for O(n)
   - Prefix sums for O(1) queries
"""

if __name__ == "__main__":
    print("Logarithmic examples:", logarithmic_time_examples())
    print("Linearithmic examples:", linearithmic_time_examples())
    print("Exponential examples:", exponential_time_examples())
    print("Factorial examples:", factorial_time_examples())
    print("Amortized resizes:", amortized_example())
    print("\nComplexity analysis study complete!")
