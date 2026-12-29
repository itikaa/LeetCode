class Solution(object):
    def getMaximumGold(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        self.row=len(grid)
        self.col=len(grid[0])
        self.dir=[(1,0),(-1,0),(0,1),(0,-1)]
        ans=0
        for i in range(self.row):
            for j in range(self.col):
                if grid[i][j]!=0:
                    ans= max(ans,self.check(i,j,grid,0))
        return ans
    
    def check(self,i,j,grid,sum):
        if i<0 or j<0 or i>=self.row or j>=self.col or grid[i][j]==0:
            return sum
        temp=grid[i][j]
        #visited
        grid[i][j]=0
        sum+=temp
        ans=0
        for dr,dc in self.dir:
            nr=i+dr
            nc=j+dc
            ans=max(ans,self.check(nr,nc,grid,sum))
        #backtracking 
        grid[i][j]=temp
        return ans

        