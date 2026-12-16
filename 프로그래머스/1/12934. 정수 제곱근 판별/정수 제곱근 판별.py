import math
def solution(n):
    sq = math.isqrt(n)
    if sq*sq == n:
        return (sq+1)**2
    else:
        return -1
    