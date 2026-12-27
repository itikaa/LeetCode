class Solution(object):
    dir = [(1,0), (-1,0), (0,1), (0,-1)]

    def exist(self, board, word):
        for ch in set(word):
          if sum(row.count(ch) for row in board) < word.count(ch):
              return False
        m = len(board)
        n = len(board[0])

        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0]:
                    if self.check(i,j,board,word,0):
                        return True

        return False

    def check(self,i,j,board,word,idx):

        # base condition
        if idx == len(word):
            return True

        # invalid conditions
        if (i<0 or j<0 or i>=len(board) or j>=len(board[0])
            or board[i][j] != word[idx] or board[i][j] == '#'):
            return False

        # mark visited
        temp = board[i][j]
        board[i][j] = '#'

        # explore all 4 directions
        for dx,dy in self.dir:
            if self.check(i+dx,j+dy,board,word,idx+1):
                return True

        # backtrack
        board[i][j] = temp
        return False