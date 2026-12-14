def solution(food):
    answer = ''
    for idx, i in enumerate(food):
        answer+= str(idx)*(i//2)
    return answer+'0'+answer[::-1]