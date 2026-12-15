def solution(name, yearning, photo):
    answer = []
    book=dict(zip(name,yearning))
    for i in photo:
        cnt=0
        for j in i:
            cnt+=book.get(j,0)
        answer.append(cnt)
    return answer