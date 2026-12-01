def solution(name, yearning, photo):
    answer = []
    scores= dict(zip(name,yearning))
    
    for i in photo:
        answer.append(sum(scores.get(j,0) for j in i))
    return answer