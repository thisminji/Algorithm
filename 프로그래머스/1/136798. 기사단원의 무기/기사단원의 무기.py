def solution(number, limit, power):
    answer = []
    num=[]
    
    for i in range(1,number+1):
        cnt=0
        for j in range(1,int(i**0.5)+1):
            if i%j==0:
                if j*j==i:
                    cnt+=1
                else:
                    cnt+=2
        num.append(cnt)
        
    for i in num:
        if i <= limit:
            answer.append(i)
        else:
            answer.append(power)
                
    return sum(answer)