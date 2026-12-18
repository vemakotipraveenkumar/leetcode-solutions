class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        def fun(r,c,i):
            if i==len(word):
                return True
            if r<0 or c<0 or r>=len(board) or c>=len(board[0]) or board[r][c]!=word[i]:
                return False
            temp=board[r][c]
            board[r][c]="#"
            found=fun(r-1,c,i+1) or fun(r+1,c,i+1) or fun(r,c-1,i+1) or fun(r,c+1,i+1)
            board[r][c]=temp
            return found
        for r in range(len(board)):
            for c in range(len(board[0])):
                if fun(r,c,0):
                    return True
        return False
