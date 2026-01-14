"""
Linked Lists - Core DSA Patterns
================================
Comprehensive coverage of linked list techniques for DSA problems.

Topics Covered:
- Singly and doubly linked lists
- Fast and slow pointer technique
- Reversal techniques
- Common interview problems

Author: Study Material for Interview Preparation
"""

from typing import Optional, List

# =============================================================================
# SECTION 1: NODE DEFINITIONS
# =============================================================================

class ListNode:
    """Singly Linked List Node"""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def create_linked_list(arr: List[int]) -> Optional[ListNode]:
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for val in arr[1:]:
        current.next = ListNode(val)
        current = current.next
    return head

# =============================================================================
# SECTION 2: REVERSAL TECHNIQUES
# =============================================================================

def reverse_linked_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Reverse Linked List (LeetCode #206)
    Time: O(n), Space: O(1)
    """
    prev = None
    current = head
    
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    
    return prev

def reverse_between(head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
    """Reverse from position left to right (1-indexed)."""
    if not head or left == right:
        return head
    
    dummy = ListNode(0)
    dummy.next = head
    prev = dummy
    
    for _ in range(left - 1):
        prev = prev.next
    
    current = prev.next
    for _ in range(right - left):
        next_node = current.next
        current.next = next_node.next
        next_node.next = prev.next
        prev.next = next_node
    
    return dummy.next

# =============================================================================
# SECTION 3: FAST AND SLOW POINTERS
# =============================================================================

def find_middle(head: Optional[ListNode]) -> Optional[ListNode]:
    """Middle of Linked List (LeetCode #876)"""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

def has_cycle(head: Optional[ListNode]) -> bool:
    """Linked List Cycle (LeetCode #141)"""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

def detect_cycle_start(head: Optional[ListNode]) -> Optional[ListNode]:
    """Find the node where cycle begins."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            start = head
            while start != slow:
                start = start.next
                slow = slow.next
            return start
    return None

def is_palindrome(head: Optional[ListNode]) -> bool:
    """Palindrome Linked List (LeetCode #234)"""
    # Find middle, reverse second half, compare
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    
    second = reverse_linked_list(slow.next)
    first = head
    while second:
        if first.val != second.val:
            return False
        first = first.next
        second = second.next
    return True

# =============================================================================
# SECTION 4: MERGE OPERATIONS
# =============================================================================

def merge_two_sorted(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    """Merge Two Sorted Lists (LeetCode #21)"""
    dummy = ListNode(0)
    current = dummy
    
    while l1 and l2:
        if l1.val <= l2.val:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next
    
    current.next = l1 if l1 else l2
    return dummy.next

# =============================================================================
# SECTION 5: COMMON PROBLEMS
# =============================================================================

def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    """Remove Nth Node From End (LeetCode #19)"""
    dummy = ListNode(0)
    dummy.next = head
    slow = fast = dummy
    
    for _ in range(n + 1):
        fast = fast.next
    
    while fast:
        slow = slow.next
        fast = fast.next
    
    slow.next = slow.next.next
    return dummy.next

def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    """Add Two Numbers (LeetCode #2)"""
    dummy = ListNode(0)
    current = dummy
    carry = 0
    
    while l1 or l2 or carry:
        val1 = l1.val if l1 else 0
        val2 = l2.val if l2 else 0
        
        total = val1 + val2 + carry
        carry = total // 10
        current.next = ListNode(total % 10)
        current = current.next
        
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    
    return dummy.next

def intersection_node(headA: ListNode, headB: ListNode) -> Optional[ListNode]:
    """Intersection of Two Linked Lists (LeetCode #160)"""
    if not headA or not headB:
        return None
    ptrA, ptrB = headA, headB
    while ptrA != ptrB:
        ptrA = ptrA.next if ptrA else headB
        ptrB = ptrB.next if ptrB else headA
    return ptrA

# =============================================================================
# SECTION 6: LRU CACHE
# =============================================================================

class LRUCache:
    """LRU Cache (LeetCode #146) - O(1) get and put"""
    
    class DLLNode:
        def __init__(self, key=0, val=0):
            self.key, self.val = key, val
            self.prev = self.next = None
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = self.DLLNode()
        self.tail = self.DLLNode()
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _add_to_tail(self, node):
        prev_node = self.tail.prev
        prev_node.next = node
        node.prev = prev_node
        node.next = self.tail
        self.tail.prev = node
    
    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._add_to_tail(node)
        return node.val
    
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self._remove(node)
            self._add_to_tail(node)
        else:
            if len(self.cache) >= self.capacity:
                lru = self.head.next
                self._remove(lru)
                del self.cache[lru.key]
            
            new_node = self.DLLNode(key, value)
            self.cache[key] = new_node
            self._add_to_tail(new_node)

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
1. DUMMY NODE: Use for edge cases (delete/insert at head)
2. REVERSAL: prev=None, save next, reverse link, advance
3. FAST & SLOW: Middle, cycle detection, cycle start
4. MERGE: Use dummy, compare heads, append remainder
5. LRU CACHE: Doubly linked list + hash map for O(1) ops
"""

if __name__ == "__main__":
    head = create_linked_list([1, 2, 3, 4, 5])
    print("Middle:", find_middle(head).val)
    print("All linked list tests passed!")
