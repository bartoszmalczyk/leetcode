from collections import deque 
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        queue = deque([])
        fresh = 0
        m = len(grid)
        n = len(grid[0])
        directions = {(0, 1), (0, -1), (-1, 0), (1,0)}
        seen = set()
        for i in range(m):
            for j in range(n):
                val = grid[i][j]
                if val == 1:
                    fresh += 1
                elif val == 2:
                    queue.append((i,j))
                    seen.add((i,j))
        level = 0 
        if fresh == 0:
            return 0 

        while queue:
            for _ in range(len(queue)):
                x,y = queue.popleft()
                if grid[x][y] == 1:
                    fresh -= 1

                for xx,yy in directions:
                    if 0 <= x + xx < m and 0 <= y + yy < n:
                        val = grid[x + xx][y + yy] 
                        if (x + xx, y + yy) not in seen and val != 0:
                            queue.append((x + xx, y + yy))
                        seen.add((x + xx, y + yy))
            level += 1 

        if fresh != 0: 
            return -1 
        return level - 1
            