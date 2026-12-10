def solution(arr1, arr2):
    answer = []
    
    for a,b in zip(arr1, arr2):
        k=[]
        for x,y in zip(a,b):
            k.append(x+y)
        answer.append(k) 
    return answer