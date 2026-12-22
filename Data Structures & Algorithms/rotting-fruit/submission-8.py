from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        mins = 0
        rotting = []
        oranges = []
        rotted = 0
        directions = [(0,1),(1,0),(-1,0),(0,-1)]
            
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c]==2:
                    rotting.append((r,c))
                if grid[r][c]==1:
                    oranges.append((r,c))
        if not oranges:
            return 0
        if not rotting and oranges:
            return -1
        q = deque(rotting)
        while q:
            for i in range(len(q)):
                r,c = q.popleft()

                for dr,dc in directions:
                    nr,nc = r+dr,c+dc
                    if nr<len(grid) and nr>=0 and nc <len(grid[nr]) and nc>=0:
                        if grid[nr][nc]== 1:
                            print(mins,nr,nc)
                            rotted+=1
                            grid[nr][nc] = 2
                            q.append((nr,nc))
            mins+=1
        if len(oranges) == rotted and rotting:
            return mins-1
        else:
            return -1

        