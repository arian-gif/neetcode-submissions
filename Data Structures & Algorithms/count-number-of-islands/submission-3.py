from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0

        def bfs(row,col):
            q = deque([(row,col)])
            directions = [(0,1),(1,0),(0,-1),(-1,0)]
            if grid[row][col]=="1":
                    grid[row][col]="0"
            while q:
                r, c = q.popleft()
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc
                    if nr<len(grid) and nr>=0 and nc<len(grid[nr]) and nc>=0:
                        if grid[nr][nc]=="1":
                            grid[nr][nc]="0"
                            q.append((nr,nc))

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j]=="1":
                    bfs(i,j)
                    count+=1
        return count




        