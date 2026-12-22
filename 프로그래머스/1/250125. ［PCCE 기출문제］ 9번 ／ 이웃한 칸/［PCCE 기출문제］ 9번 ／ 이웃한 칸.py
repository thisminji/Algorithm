def solution(board, h, w):

    n=len(board)
    count=0
    dh=[0, 1, -1, 0]
    dw=[1, 0, 0, -1]
    
    for i in range(4):
        xh=h+dh[i]
        xw=w+dw[i]
        
        if 0<=xh<n and 0<=xw<n:
            if board[h][w]==board[xh][xw]:
                count+=1     
    return count