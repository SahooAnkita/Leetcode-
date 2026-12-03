from collections import deque

class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:

        n = len(board)
        target = n * n

        # Convert square number to (row, col)
        def get_position(square):
            square -= 1

            row = n - 1 - square // n
            col = square % n

            # Reverse column for every alternate row
            if (n - 1 - row) % 2 == 1:
                col = n - 1 - col

            return row, col

        queue = deque([(1, 0)])
        visited = {1}

        while queue:
            current, moves = queue.popleft()

            # Try all possible dice rolls
            for next_square in range(
                current + 1,
                min(current + 6, target) + 1
            ):

                row, col = get_position(next_square)

                # Snake or ladder
                if board[row][col] != -1:
                    destination = board[row][col]
                else:
                    destination = next_square

                if destination == target:
                    return moves + 1

                if destination not in visited:
                    visited.add(destination)
                    queue.append((destination, moves + 1))

        return -1