class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = collections.deque()

        ROWS = len(grid)
        COLS = len(grid[0])

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append([r, c, 0])

        directions = [(0,1), (1,0), (-1,0), (0,-1)]

        while q:
            for _ in range(len(q)):
                r, c, depth = q.popleft()

                for dr, dc in directions:
                    new_row = r + dr 
                    new_col = c + dc

                    if new_row in range(ROWS) and new_col in range(COLS) and grid[new_row][new_col] == 2147483647:
                        grid[new_row][new_col] = depth + 1
                        q.append([new_row, new_col, depth + 1])



        