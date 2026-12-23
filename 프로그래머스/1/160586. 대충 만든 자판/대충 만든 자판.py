def solution(keymap, targets):
    answer = []
    book={}
    
    for i in keymap:
        for idx, j in enumerate(i,start=1):
            if j not in book:
                book[j]=idx
            else:
                book[j]=min(idx,book[j])
    
    for i in targets:
        cnt=0
        for j in i:
            if j in book:
                cnt+=book.get(j)
            else:
                cnt=-1
                break
        answer.append(cnt)
    return answer