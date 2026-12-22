def solution(N, stages):
    stage={}
    for i in stages:
        stage[i]=stage.get(i,0)+1
    
    fail={}
    total=len(stages)
    
    for i in range(1,N+1):
        if total==0:
            fail[i]=0
        else:
            fail[i]=stage.get(i,0)/total
            total=total-stage.get(i,0)

    return sorted(fail,key=lambda x:fail[x],reverse=True)
