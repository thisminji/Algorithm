def solution(data, ext, val_ext, sort_by):
    answer = []
    columns=['code','date','maximum','remain']
    
    for i in data:
        if i[columns.index(ext)]<val_ext:
            answer.append(i)
    
    return sorted(answer, key=lambda x:x[columns.index(sort_by)])