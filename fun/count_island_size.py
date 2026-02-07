from collections import deque

class Grid:

    def __init__(self, n, m):

       self.grid = [[0 for _ in range(m)] for _ in range(n)]

    def __init__(self, mat):
        self.grid = mat

    def printGrid(self):

       for row in self.grid:
            print(row)

    def createIsland(self):

        for i in range(len(self.grid)):
            self.grid[i][len(self.grid[0])//2] = 1
        
        for j in range(len(self.grid[0])):
            self.grid[len(self.grid)//2][j] = 1
    
    def countIslandSize(self):

        q = deque()
        count = 0
        visited = [[0 for _ in range(len(self.grid[0]))] for _ in range(len(self.grid))]

        for i in range(len(self.grid)):
            for j in range(len(self.grid[0])):

                if(self.grid[i][j] == 1):
                    q.append([i,j])
                    visited[i][j] = 1
                    break
            break

        while(len(q) > 0):

            i, j = q.popleft()
            count += 1

            if(i > 0 and self.grid[i-1][j] == 1 and visited[i-1][j] == 0):
                q.append([i-1, j])
                visited[i-1][j] = 1
            if(j > 0 and self.grid[i][j-1] == 1 and visited[i][j-1] == 0):
                q.append([i, j-1])
                visited[i][j-1] = 1
            if(i < len(self.grid)-1 and self.grid[i+1][j] == 1 and visited[i+1][j] == 0):
                q.append([i+1, j])
                visited[i+1][j] = 1
            if(j < len(self.grid[0])-1 and self.grid[i][j+1] == 1 and visited[i][j+1] == 0):
                q.append([i, j+1])
                visited[i][j+1] = 1

        return count
        

#g = Grid(5, 6)
mat = ([0, 1, 0], [0, 1, 0])
g = Grid(mat)
print("+++++++++++++++++++")
#g.createIsland()
g.printGrid()
print("+++++++++++++++++++")
print(g.countIslandSize())