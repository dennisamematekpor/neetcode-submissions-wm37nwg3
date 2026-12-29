"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        original_to_clone = {}

        def clone_node(original_node):

            if original_node in original_to_clone:
                return original_to_clone[original_node]

            cloned_node = Node(original_node.val)

            original_to_clone[original_node] = cloned_node
            
            for original_neighbor in original_node.neighbors:
                cloned_neighbor = clone_node(original_neighbor)
                cloned_node.neighbors.append(cloned_neighbor)
            
            return cloned_node


        return clone_node(node)