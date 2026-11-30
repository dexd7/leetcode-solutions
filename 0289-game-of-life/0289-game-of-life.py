class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        dirs = [(1,0),(0,1),(-1,0),(0,-1),(-1,-1),(-1,1),(1,1),(1,-1)]
                #down  right  up   left  diagTL   diagTR  diagBR  diagBL
        def change_needed(status, r, c):
            live_neighbors = 0
            for dr, dc in dirs:
                newr, newc = r+dr, c+dc
                if (0<=newr<len(board)) and (0<=newc<len(board[0])) and board[newr][newc] == 1:
                    live_neighbors+=1
            if status and live_neighbors<2: return True
            if status and live_neighbors>3: return True
            if not status and live_neighbors==3: return True
        points_need_changing = []
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 1:
                    if change_needed(True, i, j):
                        points_need_changing.append((i,j))
                else:
                    if change_needed(False, i, j):
                        points_need_changing.append((i,j))
        for i, j in points_need_changing:
            if board[i][j] == 0:
                board[i][j] = 1
            else:
                board[i][j] = 0
