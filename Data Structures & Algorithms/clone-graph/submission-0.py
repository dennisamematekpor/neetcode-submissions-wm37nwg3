"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        original_to_clone = {}

        def clone_node(original_node):
            # If this node was already cloned, reuse the clone.
            # This also stops infinite loops in graphs with cycles.
            if original_node in original_to_clone:
                return original_to_clone[original_node]

            cloned_node = Node(original_node.val)

            # Register the clone before visiting neighbors,
            # so a neighbor that points back to this node finds it.
            original_to_clone[original_node] = cloned_node

            for original_neighbor in original_node.neighbors:
                cloned_neighbor = clone_node(original_neighbor)
                cloned_node.neighbors.append(cloned_neighbor)

            return cloned_node

        return clone_node(node)