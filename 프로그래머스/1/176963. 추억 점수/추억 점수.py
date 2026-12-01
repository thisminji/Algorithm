def solution(name, yearning, photo):
    answer = []
    scores={name:score for name, score in zip(name,yearning)}
    
    for i in photo:
        result=0
        for j in i:
            result+=scores.get(j,0)
        answer.append(result)
    return answer