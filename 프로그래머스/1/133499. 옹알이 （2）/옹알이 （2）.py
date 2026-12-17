def solution(babbling):
    answer = 0
    possible=["aya", "ye", "woo", "ma" ]
    for i in babbling:
        for j in possible:
            if j*2 not in i:
                i=i.replace(j,' ')
        if i.strip()=='':
            answer+=1
            
    return answer