class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])

        def dfs(row, col, index):
            # All characters matched
            if index == len(word):
                return True

            # Out of bounds
            if row < 0 or row >= rows or col < 0 or col >= cols:
                return False

            # Character doesn't match
            if board[row][col] != word[index]:
                return False

            # Mark as visited
            original = board[row][col]
            board[row][col] = '#'

            # Explore 4 directions
            found = (
                dfs(row + 1, col, index + 1) or
                dfs(row - 1, col, index + 1) or
                dfs(row, col + 1, index + 1) or
                dfs(row, col - 1, index + 1)
            )

            # Restore cell for backtracking
            board[row][col] = original

            return found

        # Try every cell as the starting point
        for row in range(rows):
            for col in range(cols):
                if dfs(row, col, 0):
                    return True

        return False