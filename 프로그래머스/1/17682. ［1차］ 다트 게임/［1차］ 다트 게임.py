def solution(dartResult):
    scores=[]
    num=''
    for i in dartResult:
        if i.isdigit():
            num+=i
        elif i in ['S','D','T']:
            if i == 'S':
                scores.append(int(num)**1)
            elif i == 'D':
                scores.append(int(num)**2)
            elif i == 'T':
                scores.append(int(num)**3)
            num=''
        elif i=='*':
            scores[-1]*=2
            if len(scores)>=2:
                scores[-2]*=2
            
        elif i=='#':
            scores[-1]*=-1
            
    return sum(scores)