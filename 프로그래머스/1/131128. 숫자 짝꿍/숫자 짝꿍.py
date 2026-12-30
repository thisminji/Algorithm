def solution(X, Y):
    answer = ''
    
    for i in range(9,-1,-1):
        x_cnt=X.count(str(i))
        y_cnt=Y.count(str(i))
        answer+=str(i)*min(x_cnt,y_cnt)
    if answer=='':
        return '-1'
    elif answer[0]=='0':
        return '0'      
    return answer