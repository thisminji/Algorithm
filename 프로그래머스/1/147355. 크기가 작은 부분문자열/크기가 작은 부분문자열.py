def solution(t, p):
    answer = 0
    x=len(p)
    
    y=len(t)
    
    for i in range(y-x+1):
        if int(t[i:i+x])<=int(p):
            answer+=1    
    return answer

