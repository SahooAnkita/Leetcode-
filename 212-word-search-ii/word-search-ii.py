class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        # Build Trie
        root = TrieNode()

        for word in words:
            current = root
            for char in word:
                if char not in current.children:
                    current.children[char] = TrieNode()
                current = current.children[char]

            current.word = word

        rows = len(board)
        cols = len(board[0])
        result = []

        def dfs(row, col, node):
            char = board[row][col]

            # Current character is not a Trie prefix
            if char not in node.children:
                return

            next_node = node.children[char]

            # Complete word found
            if next_node.word is not None:
                result.append(next_node.word)
                # Prevent adding the same word again
                next_node.word = None

            # Mark current cell as visited
            board[row][col] = '#'

            # Explore 4 directions
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

            for dr, dc in directions:
                new_row = row + dr
                new_col = col + dc

                if (0 <= new_row < rows and
                    0 <= new_col < cols and
                    board[new_row][new_col] != '#'):

                    dfs(new_row, new_col, next_node)

            # Restore cell
            board[row][col] = char

            # Optional Trie pruning
            if not next_node.children and next_node.word is None:
                del node.children[char]

        # Start DFS from every cell
        for row in range(rows):
            for col in range(cols):
                dfs(row, col, root)

        return result