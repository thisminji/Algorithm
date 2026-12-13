def solution(s):
    answer = ''
    words=s.split(' ')
    for n in words:
        for idx, w in enumerate(n):
            if idx%2==0:
                answer+=w.upper()
            else:
                answer+=w.lower()
        answer+=' '
    return answer[:-1]