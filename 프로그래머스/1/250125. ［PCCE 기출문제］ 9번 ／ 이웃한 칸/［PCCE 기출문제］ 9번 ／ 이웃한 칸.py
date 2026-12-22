def solution(board, h, w):
    n=len(board)
    dh=[0, 1, -1, 0]
    dw=[1, 0, 0, -1]
    cnt=0
    
    for i in range(4):
        xw=w+dw[i]
        xh=h+dh[i]
        
        if 0<=xw<n and 0<=xh<n:
            if board[h][w]==board[xh][xw]:
                cnt+=1
    return cnt