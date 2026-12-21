from itertools import combinations
def solution(nums):
    answer = 0
    for i in combinations(nums,3):
        total=sum(i)
        for j in range(2,int(total**(0.5))+1):
            if total%j==0:
                break
        else :
            answer+=1
    return answer