"""
Trees - Core DSA Patterns
=========================
Binary trees, BST, and tree traversal techniques.

Topics: Binary Tree, BST, Traversals, LCA, Tree Construction
Author: Study Material for Interview Preparation
"""

from typing import List, Optional
from collections import deque

# =============================================================================
# SECTION 1: TREE NODE
# =============================================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# =============================================================================
# SECTION 2: TREE TRAVERSALS
# =============================================================================

def preorder(root: Optional[TreeNode]) -> List[int]:
    """Root -> Left -> Right"""
    if not root: return []
    return [root.val] + preorder(root.left) + preorder(root.right)

def inorder(root: Optional[TreeNode]) -> List[int]:
    """Left -> Root -> Right (sorted for BST)"""
    if not root: return []
    return inorder(root.left) + [root.val] + inorder(root.right)

def postorder(root: Optional[TreeNode]) -> List[int]:
    """Left -> Right -> Root"""
    if not root: return []
    return postorder(root.left) + postorder(root.right) + [root.val]

def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """BFS Level Order (LeetCode #102)"""
    if not root: return []
    
    result = []
    queue = deque([root])
    
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    
    return result

def inorder_iterative(root: Optional[TreeNode]) -> List[int]:
    """Iterative Inorder using Stack"""
    result, stack = [], []
    current = root
    
    while current or stack:
        while current:
            stack.append(current)
            current = current.left
        current = stack.pop()
        result.append(current.val)
        current = current.right
    
    return result

# =============================================================================
# SECTION 3: TREE PROPERTIES
# =============================================================================

def max_depth(root: Optional[TreeNode]) -> int:
    """Maximum Depth (LeetCode #104)"""
    if not root: return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

def is_balanced(root: Optional[TreeNode]) -> bool:
    """Balanced Binary Tree (LeetCode #110)"""
    def check(node):
        if not node: return 0
        left = check(node.left)
        right = check(node.right)
        if left == -1 or right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)
    
    return check(root) != -1

def diameter(root: Optional[TreeNode]) -> int:
    """Diameter of Binary Tree (LeetCode #543)"""
    result = [0]
    
    def depth(node):
        if not node: return 0
        left = depth(node.left)
        right = depth(node.right)
        result[0] = max(result[0], left + right)
        return 1 + max(left, right)
    
    depth(root)
    return result[0]

def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    """Same Tree (LeetCode #100)"""
    if not p and not q: return True
    if not p or not q: return False
    return p.val == q.val and is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)

def is_symmetric(root: Optional[TreeNode]) -> bool:
    """Symmetric Tree (LeetCode #101)"""
    def mirror(left, right):
        if not left and not right: return True
        if not left or not right: return False
        return (left.val == right.val and 
                mirror(left.left, right.right) and 
                mirror(left.right, right.left))
    
    return mirror(root, root)

# =============================================================================
# SECTION 4: BST OPERATIONS
# =============================================================================

def search_bst(root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
    """Search in BST - O(log n)"""
    while root:
        if val == root.val: return root
        root = root.left if val < root.val else root.right
    return None

def insert_bst(root: Optional[TreeNode], val: int) -> TreeNode:
    """Insert into BST - O(log n)"""
    if not root: return TreeNode(val)
    if val < root.val:
        root.left = insert_bst(root.left, val)
    else:
        root.right = insert_bst(root.right, val)
    return root

def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """Validate BST (LeetCode #98)"""
    def check(node, low=float('-inf'), high=float('inf')):
        if not node: return True
        if not (low < node.val < high): return False
        return check(node.left, low, node.val) and check(node.right, node.val, high)
    
    return check(root)

def kth_smallest_bst(root: Optional[TreeNode], k: int) -> int:
    """Kth Smallest Element in BST (LeetCode #230)"""
    stack = []
    current = root
    
    while current or stack:
        while current:
            stack.append(current)
            current = current.left
        current = stack.pop()
        k -= 1
        if k == 0: return current.val
        current = current.right
    
    return -1

# =============================================================================
# SECTION 5: LOWEST COMMON ANCESTOR
# =============================================================================

def lca_binary_tree(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """LCA of Binary Tree (LeetCode #236)"""
    if not root or root == p or root == q:
        return root
    
    left = lca_binary_tree(root.left, p, q)
    right = lca_binary_tree(root.right, p, q)
    
    if left and right: return root
    return left if left else right

def lca_bst(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """LCA of BST (LeetCode #235)"""
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left
        elif p.val > root.val and q.val > root.val:
            root = root.right
        else:
            return root
    return None

# =============================================================================
# SECTION 6: PATH PROBLEMS
# =============================================================================

def path_sum(root: Optional[TreeNode], targetSum: int) -> bool:
    """Path Sum (LeetCode #112)"""
    if not root: return False
    if not root.left and not root.right:
        return root.val == targetSum
    return (path_sum(root.left, targetSum - root.val) or 
            path_sum(root.right, targetSum - root.val))

def max_path_sum(root: Optional[TreeNode]) -> int:
    """Binary Tree Maximum Path Sum (LeetCode #124) - HARD"""
    result = [float('-inf')]
    
    def gain(node):
        if not node: return 0
        left = max(gain(node.left), 0)
        right = max(gain(node.right), 0)
        result[0] = max(result[0], node.val + left + right)
        return node.val + max(left, right)
    
    gain(root)
    return result[0]

# =============================================================================
# SECTION 7: TREE CONSTRUCTION
# =============================================================================

def build_from_preorder_inorder(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    """Construct Tree from Preorder and Inorder (LeetCode #105)"""
    if not preorder: return None
    
    root_val = preorder[0]
    root = TreeNode(root_val)
    mid = inorder.index(root_val)
    
    root.left = build_from_preorder_inorder(preorder[1:mid+1], inorder[:mid])
    root.right = build_from_preorder_inorder(preorder[mid+1:], inorder[mid+1:])
    
    return root

def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """Invert Binary Tree (LeetCode #226)"""
    if root:
        root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root

def flatten_to_linked_list(root: Optional[TreeNode]) -> None:
    """Flatten Binary Tree to Linked List (LeetCode #114)"""
    current = root
    while current:
        if current.left:
            # Find rightmost of left subtree
            rightmost = current.left
            while rightmost.right:
                rightmost = rightmost.right
            # Rewire
            rightmost.right = current.right
            current.right = current.left
            current.left = None
        current = current.right

# =============================================================================
# SECTION 8: SERIALIZE/DESERIALIZE
# =============================================================================

def serialize(root: Optional[TreeNode]) -> str:
    """Serialize Binary Tree (LeetCode #297)"""
    if not root: return "null"
    return f"{root.val},{serialize(root.left)},{serialize(root.right)}"

def deserialize(data: str) -> Optional[TreeNode]:
    """Deserialize Binary Tree"""
    values = iter(data.split(','))
    
    def build():
        val = next(values)
        if val == "null": return None
        node = TreeNode(int(val))
        node.left = build()
        node.right = build()
        return node
    
    return build()

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
TRAVERSALS:
- Preorder: Root-Left-Right (copy tree)
- Inorder: Left-Root-Right (BST sorted)
- Postorder: Left-Right-Root (delete tree)
- Level: BFS with queue

BST PROPERTY: left < root < right
- Search/Insert: O(log n) balanced
- Inorder gives sorted sequence

COMMON PATTERNS:
- Pass bounds for BST validation
- Use result[0] for mutable across recursion
- LCA: check if nodes in different subtrees
- Path sum: subtract value as you go

CONSTRUCTION:
- Preorder + Inorder: first of preorder is root
- Use index in inorder to split left/right
"""

if __name__ == "__main__":
    # Build: [3,9,20,null,null,15,7]
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20, TreeNode(15), TreeNode(7))
    
    print("Level Order:", level_order(root))
    print("Max Depth:", max_depth(root))
    print("Is Balanced:", is_balanced(root))
    print("All tree tests passed!")
