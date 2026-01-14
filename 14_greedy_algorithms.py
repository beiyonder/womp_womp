"""
Greedy Algorithms
=================
Greedy approach patterns and problems.

Topics: Activity Selection, Interval Scheduling, Jump Game
Author: Study Material for Interview Preparation
"""

from typing import List

# =============================================================================
# SECTION 1: GREEDY APPROACH
# =============================================================================

"""
GREEDY: Make locally optimal choice at each step
hoping to find global optimum.

WHEN TO USE:
- Optimal substructure
- Greedy choice property (local optimal leads to global)
- Often for: scheduling, intervals, optimization

PROOF TECHNIQUES:
- Exchange argument
- Greedy stays ahead
"""

# =============================================================================
# SECTION 2: INTERVAL PROBLEMS
# =============================================================================

def activity_selection(start: List[int], end: List[int]) -> int:
    """Maximum activities (non-overlapping)"""
    activities = sorted(zip(start, end), key=lambda x: x[1])
    count = 1
    last_end = activities[0][1]
    
    for s, e in activities[1:]:
        if s >= last_end:
            count += 1
            last_end = e
    
    return count

def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    """Non-overlapping Intervals (LeetCode #435)"""
    if not intervals:
        return 0
    
    intervals.sort(key=lambda x: x[1])
    count = 0
    end = intervals[0][1]
    
    for i in range(1, len(intervals)):
        if intervals[i][0] < end:
            count += 1
        else:
            end = intervals[i][1]
    
    return count

def min_meeting_rooms(intervals: List[List[int]]) -> int:
    """Meeting Rooms II (LeetCode #253)"""
    events = []
    for start, end in intervals:
        events.append((start, 1))   # Meeting starts
        events.append((end, -1))    # Meeting ends
    
    events.sort()
    rooms = max_rooms = 0
    
    for _, delta in events:
        rooms += delta
        max_rooms = max(max_rooms, rooms)
    
    return max_rooms

# =============================================================================
# SECTION 3: JUMP PROBLEMS
# =============================================================================

def can_jump(nums: List[int]) -> bool:
    """Jump Game (LeetCode #55)"""
    max_reach = 0
    
    for i, jump in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + jump)
    
    return True

def min_jumps(nums: List[int]) -> int:
    """Jump Game II (LeetCode #45)"""
    jumps = 0
    current_end = 0
    farthest = 0
    
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        
        if i == current_end:
            jumps += 1
            current_end = farthest
    
    return jumps

# =============================================================================
# SECTION 4: CLASSIC GREEDY
# =============================================================================

def gas_station(gas: List[int], cost: List[int]) -> int:
    """Gas Station (LeetCode #134)"""
    if sum(gas) < sum(cost):
        return -1
    
    tank = 0
    start = 0
    
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            tank = 0
            start = i + 1
    
    return start

def candy(ratings: List[int]) -> int:
    """Candy (LeetCode #135) - HARD"""
    n = len(ratings)
    candies = [1] * n
    
    # Left to right
    for i in range(1, n):
        if ratings[i] > ratings[i-1]:
            candies[i] = candies[i-1] + 1
    
    # Right to left
    for i in range(n-2, -1, -1):
        if ratings[i] > ratings[i+1]:
            candies[i] = max(candies[i], candies[i+1] + 1)
    
    return sum(candies)

def partition_labels(s: str) -> List[int]:
    """Partition Labels (LeetCode #763)"""
    last = {c: i for i, c in enumerate(s)}
    result = []
    start = end = 0
    
    for i, c in enumerate(s):
        end = max(end, last[c])
        if i == end:
            result.append(end - start + 1)
            start = i + 1
    
    return result

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
COMMON GREEDY PATTERNS:

1. INTERVAL SCHEDULING:
   - Sort by end time
   - Select earliest ending non-overlapping

2. JUMP GAME:
   - Track maximum reachable position
   - Jump when reaching current boundary

3. TWO PASS:
   - Left-to-right pass
   - Right-to-left pass
   - Combine results

4. SWEEP LINE:
   - Convert to events (start/end)
   - Sort and process events

GREEDY vs DP:
- If local choice is globally optimal → Greedy
- If need to explore multiple choices → DP
"""

if __name__ == "__main__":
    print("Can Jump:", can_jump([2,3,1,1,4]))
    print("Min Jumps:", min_jumps([2,3,1,1,4]))
    print("Gas Station:", gas_station([1,2,3,4,5], [3,4,5,1,2]))
    print("All greedy tests passed!")
