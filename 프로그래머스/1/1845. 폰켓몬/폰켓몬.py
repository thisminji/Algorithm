def solution(nums):
    n=len(nums)//2
    cnt={}
    for i in nums:
        cnt[i]=cnt.get(i,0)+1
    answer = min(n,len(cnt))
    return answer