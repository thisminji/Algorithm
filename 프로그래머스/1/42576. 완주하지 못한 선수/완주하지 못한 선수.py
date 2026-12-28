def solution(participant, completion):
    cnt={}
    for i in participant:
        cnt[i]=cnt.get(i,0)+1
    for i in completion:
        cnt[i]-=1

    for key,value in cnt.items():
        if value==1:
            return key