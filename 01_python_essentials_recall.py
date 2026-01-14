"""
=============================================================================
PYTHON ESSENTIALS - TOTAL RECALL TEST
=============================================================================

Pure knowledge test. No hints. No blanks. Just questions.
Write your answers below each question, then check against the answer key.

"""

# =============================================================================
# PART 1: TIME COMPLEXITY RECALL
# =============================================================================

"""
Q1. State the time complexity for ALL of these list operations:
    - Access by index -- O(1)
    - Append -- O(1)
    - Insert at arbitrary position -- O(n)
    - Delete by index -- O(n)
    - Search using 'in' -- O(N)
    - Slicing k elements -- O(k)
    - Sorting -- O(n log n)
"""
# YOUR ANSWER:


"""
Q2. State the average AND worst-case time complexity for dictionary operations:
    - Access
    - Insert  
    - Delete
    - Key search
"""
# YOUR ANSWER:
#1. a o(1), w o(n) -- for all


"""
Q3. State the time complexity for set operations:
    - Add
    - Remove
    - Membership check
    - Union of two sets
    - Intersection of two sets
"""
# YOUR ANSWER:


"""
Q4. Why is string concatenation O(n)? What does this mean for loops?
"""
# YOUR ANSWER:


"""
Q5. What makes tuples different from lists in terms of hashability?
    Why does this matter?
"""
# YOUR ANSWER:


# =============================================================================
# PART 2: COMPREHENSIONS
# =============================================================================

"""
Q6. Write the general syntax for:
    a) List comprehension
    b) Dict comprehension
    c) Set comprehension
    d) Generator expression 
"""
# YOUR ANSWER:
# 1. liss = [i for i in range(46)]
# 2. dick = {ord(num1): num1**2 for num1 in range(97, 112)}
# 3. se = {i for i in range(21)}
# 4. generator_expression_for_sum = sum(i for i in range(1e10)) # don't have to create list in memory 
"""
Q7. Why are comprehensions faster than equivalent for loops?
    Give at least 2 reasons.
"""
# YOUR ANSWER:
# the fucking reason why comprehensions are faster than equivalent loops is that, comprehensions don't create extra memory overhead
# for iterators i guess. 
# am i right? no, compreh.. are optimised at bytecode level + avoid function call overhead. functions like append, insert, remove etc. 

"""
Q8. Write code to flatten this matrix into a single list:
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
"""
# YOUR ANSWER:
flat_list = []
for row in matrix: 
    for i in row:
        flat_list.append(i)

fla_li = [i for row in matrix for i in row]

"""
Q9. Write code to invert a dictionary (swap keys and values):
    original = {'a': 1, 'b': 2, 'c': 3}
    # Should become: {1: 'a', 2: 'b', 3: 'c'}
"""
# YOUR ANSWER:
original {value: key for key, value in original.items()}

"""
Q10. What is the difference between [] and () in comprehension syntax?
     When would you prefer one over the other?
"""
# YOUR ANSWER:
# [] creates a list in memory, () creates a generator

# =============================================================================
# PART 3: GENERATORS
# =============================================================================

"""
Q11. What keyword converts a regular function into a generator?
"""
# YOUR ANSWER:
yield 

"""
Q12. List 3 benefits of using generators over lists.
"""
# YOUR ANSWER:


"""
Q13. Write a generator function that yields Fibonacci numbers up to a limit.
"""
# YOUR ANSWER:


"""
Q14. Write a generator that can produce an infinite sequence of numbers.
"""
# YOUR ANSWER:


"""
Q15. Explain the "generator pipeline" pattern and why it's memory efficient.
"""
# YOUR ANSWER:


# =============================================================================
# PART 4: LAMBDA & FUNCTIONAL PROGRAMMING
# =============================================================================

"""
Q16. Write the syntax for a lambda function.
"""
# YOUR ANSWER:


"""
Q17. Given points = [(1, 5), (3, 2), (2, 8)], write code to:
    a) Sort by the second element (y-coordinate)
    b) Sort by distance from origin
    c) Sort by x first, then by y
    d) Sort by distance from origin in descending order
"""
# YOUR ANSWER:


"""
Q18. Explain what map(), filter(), and reduce() do.
     Write an example of each.
"""
# YOUR ANSWER:
# these are functional programming tools, helps define the tranformation on a datastructure 
# to create a new transformed one rather than transforming the original one. 

"""
Q19. What module must you import to use reduce()?
"""
# YOUR ANSWER:
from functools import reduce

"""
Q20. Using map, filter, and reduce together:
     Find the maximum squared value of even numbers in [1, 2, 3, 4, 5]
"""
# YOUR ANSWER:


# =============================================================================
# PART 5: COLLECTIONS MODULE
# =============================================================================

"""
Q21. Name 5 important classes from the collections module.
"""
# YOUR ANSWER:


"""
Q22. Given text = "abracadabra":
    a) Create a Counter of all characters
    b) Get the 2 most common characters
    c) How would you check if two strings are anagrams using Counter?
"""
# YOUR ANSWER:
text = "abracadabra"
Counter(text)
Counter(text).most_common(2)
Counter(text1) == Counter(text2) # to check if two strings are anagrams. 



"""
Q23. What is defaultdict? What problem does it solve?
     Show how to create a graph adjacency list using defaultdict.
"""
# YOUR ANSWER:
defaultdict(int) # to create a graph adjacency list using defaultdict.
#what problem does it solve? 
#

"""
Q24. What is deque? What operations are O(1)?
     How do you create a sliding window with automatic size limit?
"""
# YOUR ANSWER:


"""
Q25. Show Counter arithmetic: adding two Counters together.
"""
# YOUR ANSWER:


# =============================================================================
# PART 6: ITERTOOLS
# =============================================================================

"""
Q26. Explain the difference between:
    - permutations
    - combinations  
    - combinations_with_replacement
    - product
"""
# YOUR ANSWER:


"""
Q27. Write code to generate all 3-bit binary combinations using itertools.
"""
# YOUR ANSWER:


"""
Q28. How do you flatten multiple iterables into one using itertools?
     Example: [1, 2], [3, 4], [5] → [1, 2, 3, 4, 5]
"""
# YOUR ANSWER:


"""
Q29. How do you compute running totals using itertools?
     Example: [1, 2, 3, 4] → [1, 3, 6, 10]
"""
# YOUR ANSWER:


"""
Q30. What does itertools.groupby() do? What's the important caveat?
"""
# YOUR ANSWER:


# =============================================================================
# PART 7: FUNCTOOLS
# =============================================================================

"""
Q31. What is memoization? Why is it critical for dynamic programming?
"""
# YOUR ANSWER:


"""
Q32. Write a memoized Fibonacci function using the appropriate decorator.
     What are the two decorator options in Python 3.9+?
"""
# YOUR ANSWER:


"""
Q33. What does functools.partial do? Write an example.
"""
# YOUR ANSWER:


"""
Q34. When would you use cmp_to_key? Write the comparison function 
     needed to sort strings ['3', '30', '34', '5', '9'] to form 
     the largest possible number.
"""
# YOUR ANSWER:


"""
Q35. How do you clear the cache of an lru_cache decorated function?
"""
# YOUR ANSWER:


# =============================================================================
# PART 8: STRING MANIPULATION
# =============================================================================

"""
Q36. Why should you NEVER concatenate strings in a loop?
     What is the correct approach?
"""
# YOUR ANSWER:


"""
Q37. How do you:
    a) Get the ASCII value of a character
    b) Get a character from its ASCII value
    c) Get the 0-indexed position of 'c' in the alphabet
"""
# YOUR ANSWER:


"""
Q38. List 5 string methods for checking string properties.
"""
# YOUR ANSWER:


"""
Q39. How do you reverse a string in Python?
"""
# YOUR ANSWER:


"""
Q40. What does str.find() return if the substring is not found?
     How is this different from str.index()?
"""
# YOUR ANSWER:


# =============================================================================
# PART 9: BIT MANIPULATION
# =============================================================================

"""
Q41. Explain what each bitwise operator does:
    & | ^ ~ << >>
"""
# YOUR ANSWER:


"""
Q42. Write code to:
    a) Check if a number is even using bitwise
    b) Check if a number is a power of 2
    c) Get the ith bit of a number
    d) Set the ith bit of a number
    e) Clear the ith bit of a number
    f) Toggle the ith bit of a number
"""
# YOUR ANSWER:


"""
Q43. Explain Kernighan's algorithm for counting set bits.
     What is the key operation?
"""
# YOUR ANSWER:


"""
Q44. State the three key XOR properties.
"""
# YOUR ANSWER:


"""
Q45. Using XOR, write code to find the single number in an array
     where every other number appears exactly twice.
"""
# YOUR ANSWER:


# =============================================================================
# PART 10: PYTHON TRICKS
# =============================================================================

"""
Q46. How do you swap two variables without a temporary variable?
"""
# YOUR ANSWER:


"""
Q47. How do you unpack a list [1, 2, 3, 4, 5] into:
     first=1, middle=[2, 3, 4], last=5
"""
# YOUR ANSWER:


"""
Q48. What is the walrus operator? Write an example.
"""
# YOUR ANSWER:


"""
Q49. Explain chained comparisons. Write an example.
"""
# YOUR ANSWER:


"""
Q50. How do you:
    a) Check if ANY element satisfies a condition
    b) Check if ALL elements satisfy a condition
    c) Get a value from dict with a default if key missing
    d) Represent positive and negative infinity
"""
# YOUR ANSWER:


# =============================================================================
# PART 11: CODING CHALLENGES
# =============================================================================

"""
CHALLENGE 1: Two Sum
Given an array of integers and a target, return the indices of two 
numbers that add up to target. Use O(n) time complexity.
"""
def two_sum(nums, target):
    pass


"""
CHALLENGE 2: Valid Anagram
Return True if s2 is an anagram of s1.
"""
def is_anagram(s1, s2):
    pass


"""
CHALLENGE 3: Group Anagrams
Given a list of strings, group all anagrams together.
Example: ["eat","tea","tan","ate","nat","bat"] 
→ [["eat","tea","ate"],["tan","nat"],["bat"]]
"""
def group_anagrams(strs):
    pass


"""
CHALLENGE 4: Single Number
Every element appears twice except one. Find it.
Use O(n) time and O(1) space.
"""
def single_number(nums):
    pass


"""
CHALLENGE 5: Count Set Bits
Count the number of 1s in the binary representation of n.
Use the most efficient approach.
"""
def count_set_bits(n):
    pass


# =============================================================================
# PART 12: PATTERN MATCHING
# =============================================================================

"""
Q51. When should you use each of these?
    a) dict vs defaultdict vs Counter
    b) list vs deque
    c) for loop vs comprehension vs generator
"""
# YOUR ANSWER:


"""
Q52. What data structure/technique would you use for:
    a) O(n) lookup
    b) Frequency counting
    c) Building a graph
    d) BFS traversal
    e) Recursive DP optimization
    f) Efficient string building
"""
# YOUR ANSWER:


"""
Q53. What does n & (n-1) do? Where is it commonly used?
"""
# YOUR ANSWER:


# =============================================================================
# ANSWER KEY
# =============================================================================

SHOW_ANSWERS = False

if SHOW_ANSWERS:
    print("""
=============================================================================
ANSWER KEY
=============================================================================

PART 1: TIME COMPLEXITY
------------------------
Q1. List operations:
    - Access by index: O(1)
    - Append: O(1) amortized
    - Insert at position: O(n)
    - Delete by index: O(n)
    - Search (in): O(n)
    - Slice k elements: O(k)
    - Sort: O(n log n)

Q2. Dictionary:
    - Access/Insert/Delete/Search: O(1) average, O(n) worst

Q3. Set:
    - Add/Remove/Check: O(1) average
    - Union/Intersection: O(len(s) + len(t))

Q4. Strings are immutable, so concatenation creates a new string each time.
    In a loop, this becomes O(n²). Use ''.join(list) instead.

Q5. Tuples are immutable, so they're hashable and can be dict keys or set 
    elements. Lists cannot.

PART 2: COMPREHENSIONS
----------------------
Q6. Syntax:
    a) [expr for item in iterable if condition]
    b) {key: val for item in iterable if condition}
    c) {expr for item in iterable if condition}
    d) (expr for item in iterable if condition)

Q7. Comprehensions are faster because:
    1. Optimized at bytecode level
    2. Avoid function call overhead of append()
    3. More memory efficient (generators)

Q8. flattened = [num for row in matrix for num in row]

Q9. inverted = {v: k for k, v in original.items()}

Q10. [] creates a list (eager), () creates a generator (lazy).
     Use () for large data to save memory.

PART 3: GENERATORS
------------------
Q11. yield

Q12. Benefits:
    1. Memory efficient (generate on-the-fly)
    2. Lazy evaluation
    3. Can represent infinite sequences

Q13. def fibonacci_generator(limit):
         a, b = 0, 1
         while a < limit:
             yield a
             a, b = b, a + b

Q14. def infinite_counter(start=0):
         n = start
         while True:
             yield n
             n += 1

Q15. Chain generators together - each is lazy so no intermediate 
     lists are created. Memory stays constant regardless of data size.

PART 4: LAMBDA & FUNCTIONAL
---------------------------
Q16. lambda arguments: expression

Q17. a) sorted(points, key=lambda p: p[1])
     b) sorted(points, key=lambda p: p[0]**2 + p[1]**2)
     c) sorted(points, key=lambda p: (p[0], p[1]))
     d) sorted(points, key=lambda p: p[0]**2 + p[1]**2, reverse=True)

Q18. map: Apply function to all items → list(map(lambda x: x**2, nums))
     filter: Keep items matching condition → list(filter(lambda x: x%2==0, nums))
     reduce: Reduce to single value → reduce(lambda x,y: x*y, nums)

Q19. from functools import reduce

Q20. reduce(lambda x,y: max(x,y), 
            map(lambda x: x**2, filter(lambda x: x%2==0, nums)))

PART 5: COLLECTIONS
-------------------
Q21. Counter, defaultdict, deque, OrderedDict, namedtuple

Q22. a) Counter(text)
     b) char_count.most_common(2)
     c) Counter(s1) == Counter(s2)

Q23. defaultdict provides default values for missing keys, avoiding KeyError.
     graph = defaultdict(list)
     for u, v in edges:
         graph[u].append(v)
         graph[v].append(u)

Q24. deque: double-ended queue with O(1) append/pop at both ends.
     appendleft, append, popleft, pop are all O(1).
     sliding_window = deque(maxlen=3)

Q25. c1 + c2 adds counts together

PART 6: ITERTOOLS
-----------------
Q26. permutations: All orderings (order matters)
     combinations: Unordered selections, no repetition
     combinations_with_replacement: Unordered with repetition
     product: Cartesian product

Q27. list(itertools.product([0, 1], repeat=3))

Q28. list(itertools.chain([1,2], [3,4], [5]))

Q29. list(itertools.accumulate([1,2,3,4]))

Q30. Groups consecutive elements by key. Caveat: data must be sorted 
     by the grouping key first!

PART 7: FUNCTOOLS
-----------------
Q31. Memoization caches function results to avoid recomputation.
     Critical for DP because it turns exponential recursion into O(n).

Q32. @lru_cache(maxsize=None) or @cache (Python 3.9+)
     def fibonacci(n):
         if n < 2: return n
         return fibonacci(n-1) + fibonacci(n-2)

Q33. partial fixes some arguments of a function.
     square = partial(power, exponent=2)

Q34. Used for complex comparison logic.
     def compare(s1, s2):
         if s1 + s2 > s2 + s1: return -1
         elif s1 + s2 < s2 + s1: return 1
         return 0
     sorted(nums, key=cmp_to_key(compare))

Q35. func.cache_clear()

PART 8: STRING MANIPULATION
---------------------------
Q36. Creates new string each time (O(n²)). Use ''.join(list) instead.

Q37. a) ord('a')  → 97
     b) chr(97)   → 'a'
     c) ord('c') - ord('a')  → 2

Q38. isalpha, isdigit, isalnum, isspace, islower, isupper, 
     startswith, endswith

Q39. s[::-1]

Q40. find() returns -1; index() raises ValueError

PART 9: BIT MANIPULATION
------------------------
Q41. & AND, | OR, ^ XOR, ~ NOT, << left shift, >> right shift

Q42. a) (n & 1) == 0
     b) n > 0 and (n & (n-1)) == 0
     c) (n >> i) & 1
     d) n | (1 << i)
     e) n & ~(1 << i)
     f) n ^ (1 << i)

Q43. n & (n-1) removes rightmost set bit. Loop until n=0, count iterations.

Q44. a ^ a = 0, a ^ 0 = a, a ^ b ^ a = b

Q45. result = 0
     for num in nums:
         result ^= num
     return result

PART 10: PYTHON TRICKS
----------------------
Q46. a, b = b, a

Q47. first, *middle, last = [1, 2, 3, 4, 5]

Q48. := assigns and returns value in one expression
     if (n := len(data)) > 3: print(n)

Q49. 1 < x < 10 instead of 1 < x and x < 10

Q50. a) any(condition for x in iterable)
     b) all(condition for x in iterable)
     c) d.get('key', default)
     d) float('inf'), float('-inf')

PART 11: CODING CHALLENGES
--------------------------
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

def is_anagram(s1, s2):
    return Counter(s1) == Counter(s2)

def group_anagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        key = tuple(sorted(s))
        groups[key].append(s)
    return list(groups.values())

def single_number(nums):
    result = 0
    for num in nums:
        result ^= num
    return result

def count_set_bits(n):
    count = 0
    while n:
        n &= (n - 1)
        count += 1
    return count

PART 12: PATTERN MATCHING
-------------------------
Q51. a) dict: basic; defaultdict: need defaults; Counter: counting
     b) list: mostly index access; deque: need both ends
     c) loop: complex logic; comprehension: simple transform; 
        generator: large/infinite data

Q52. a) Hash map (dict)
     b) Counter
     c) defaultdict(list)
     d) deque
     e) @lru_cache
     f) ''.join(list)

Q53. Removes rightmost set bit. Used for: counting set bits, 
     checking power of 2.
    """)

if __name__ == "__main__":
    print("=" * 70)
    print("PYTHON ESSENTIALS - TOTAL RECALL TEST")
    print("=" * 70)
    print()
    print("53 questions + 5 coding challenges")
    print("No hints. No blanks. Pure recall.")
    print()
    print("Write your answers below each question.")
    print("Set SHOW_ANSWERS = True when done to check your work.")
    print("=" * 70)
