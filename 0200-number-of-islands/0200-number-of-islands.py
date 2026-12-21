from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        
        m = len(grid)
        n = len(grid[0])

        counter = 0

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        def bfs(r,c):
            queue = deque([(r,c)])
            while queue:
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (
                        0 <= nr < m
                        and 0 <= nc < n
                        and (nr, nc) not in seen
                        and grid[nr][nc] == "1"
                    ):
                        seen.add((nr, nc))
                        queue.append((nr, nc))


        for i in range(m):
            for j in range(n):
                if (i,j) not in seen and grid[i][j] == '1':
                    counter += 1
                    bfs(i,j)
        return counter
