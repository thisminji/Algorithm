def solution(answers):
    answer = []
    p1=[1,2,3,4,5]
    p2=[2,1,2,3,2,4,2,5]
    p3=[3,3,1,1,2,2,4,4,5,5]
    scores=[0,0,0]
    
    for idx, i in enumerate(answers):
        if p1[idx%len(p1)]==i:
            scores[0]+=1
        if p2[idx%len(p2)]==i:
            scores[1]+=1
        if p3[idx%len(p3)]==i:
            scores[2]+=1
    
    for idx, score in enumerate(scores):
        if max(scores)==score:
            answer.append(idx+1)
    return answer