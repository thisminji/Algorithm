def solution(s):
    answer = []
    count={}
    for idx, w in enumerate(s):
        if w not in count:
            answer.append(-1)
        else:
            answer.append(idx-count[w])
        count[w]=idx  
    return answer