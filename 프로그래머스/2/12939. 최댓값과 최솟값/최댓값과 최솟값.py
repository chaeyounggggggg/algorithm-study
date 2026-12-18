def solution(s):
    answer = ''
    li = [int(i) for i in s.split(" ")]
    
    return f"{min(li)} {max(li)}" 