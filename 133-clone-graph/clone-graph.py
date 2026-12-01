from typing import Optional

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if node is None:
            return None

        cloned = {}

        def dfs(current):
            # Already cloned
            if current in cloned:
                return cloned[current]

            # Create clone
            copy = Node(current.val)
            cloned[current] = copy

            # Clone all neighbors
            for neighbor in current.neighbors:
                copy.neighbors.append(dfs(neighbor))

            return copy

        return dfs(node)