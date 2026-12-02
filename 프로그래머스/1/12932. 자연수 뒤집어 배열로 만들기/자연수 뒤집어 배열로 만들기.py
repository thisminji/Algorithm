def solution(n):
    answer = []
    for n in str(n)[::-1]:
        answer.append(int(n))
    return answer