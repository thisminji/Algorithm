def solution(k, score):
    answer = []
    hall=[]
    for i in score:
        hall.append(i)
        if len(hall)>k:
            hall.remove(min(hall))
        answer.append(min(hall))
    return answer