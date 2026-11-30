def solution(dots):
    A,B,C,D=dots
    
    def slope(a,b):
        return (b[1]-a[1])/(b[0]-a[0])
    if slope(A,B)==slope(C,D):
        return 1
    if slope(A,C)==slope(B,D):
        return 1   
    if slope(A,D)==slope(B,C):
        return 1
    return 0