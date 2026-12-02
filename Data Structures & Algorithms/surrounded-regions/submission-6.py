class Solution:
    def solve(self, board: List[List[str]]) -> None:
        q = deque()
        ROWS = len(board)
        COLS = len(board[0])
        
        for r in range(ROWS):
            for c in range(COLS):
                # Check if we are on ANY of the 4 borders
                if (r == 0 or r == ROWS - 1 or c == 0 or c == COLS - 1) and board[r][c] == "O":
                    q.append((r, c))
                    board[r][c] = "T"

        directions = [(0,1), (1,0), (-1,0), (0,-1)]

        while q:
            for _ in range(len(q)):
                row, col = q.popleft()

                for dr, dc in directions:
                    new_row = row + dr
                    new_col = col + dc

                    if new_row in range(ROWS) and new_col in range(COLS) and board[new_row][new_col] == "O":
                        q.append([new_row, new_col])
                        board[new_row][new_col] = "T"

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "T":
                    board[r][c] = "O"
                elif board[r][c] == "O":
                    board[r][c] = "X"
