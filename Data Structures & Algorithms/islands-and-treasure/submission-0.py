from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid or not grid[0]:
            return
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        INF = 2147483647
        # bfs and update the distance to the treasure
        def bfs(r, c):
            queue = deque()
            queue.append((r, c))
            dist2c = 1
            visit = {(r, c)}
            while queue:
                for _ in range(len(queue)):
                    land_r, land_c = queue.popleft()
                    for dx, dy in directions:
                        new_r = land_r+dx
                        new_c = land_c+dy
                        if new_r < ROWS and new_r >= 0 and new_c < COLS and new_c >= 0 and grid[new_r][new_c] > 0 and (new_r, new_c) not in visit:
                            grid[new_r][new_c] = min(grid[new_r][new_c], dist2c)
                            visit.add((new_r, new_c))
                            queue.append((new_r, new_c))
                dist2c += 1

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    bfs(i, j)
        return None

        

            

                