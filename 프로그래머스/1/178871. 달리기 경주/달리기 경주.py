def solution(players, callings):
    rank = {name:idx for idx,name in enumerate(players)}
    
    for name in callings:
        currentidx=rank[name]
        front=players[currentidx-1]
        
        rank[name]=currentidx-1
        rank[front]=currentidx
        
        players[currentidx-1]=name
        players[currentidx]=front

    return players