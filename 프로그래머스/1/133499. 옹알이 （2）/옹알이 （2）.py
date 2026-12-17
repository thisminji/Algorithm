def solution(babbling):
    answer = 0
    possible=["aya", "ye", "woo", "ma" ]
    for i in babbling:
        flag=True
        for j in possible:
            if j*2 in i:
                flag = False
                break
        if not flag:
            continue
        for j in possible:
            i=i.replace(j,' ')
        if i.strip()=='':
            answer+=1
            
    return answer