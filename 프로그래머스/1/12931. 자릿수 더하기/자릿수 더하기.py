def solution(n):
    answer = 0

    num = int(n)
    while num>0:
        answer+= int(num%10)
        num = num//10

    return answer