def solution(s):
    answer = 0
    first=0
    left=0
    
    for i in range(len(s)):
        if first==0 and left==0:
            stand=s[i]
        if stand==s[i]:
            first+=1
        else:
            left+=1
        if first==left:
            answer+=1
            first=0
            left=0
            
    if first!=left:
        answer+=1
    return answer