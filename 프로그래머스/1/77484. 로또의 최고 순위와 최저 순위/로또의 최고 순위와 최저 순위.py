def solution(lottos, win_nums):
    zero=lottos.count(0)
    cnt=0
    rank=[6,6,5,4,3,2,1]
    
    for i in lottos:
        if i in win_nums:
            cnt+=1
    
    return [rank[cnt+zero],rank[cnt]]