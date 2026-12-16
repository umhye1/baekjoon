import math

def divisor(n):
    max_divisor = 1
    
    for i in range(2,int(math.sqrt(n))+1):
        if n % i == 0:
            if n//i <= 10000000:
                max_divisor = max(max_divisor,n//i)
            else :
                max_divisor = max(max_divisor,i)
    
    return max_divisor

def solution(begin, end):
    answer = []
    length = end - begin + 1
    answer = [1] * length
    
    for i in range(length):
        answer[i] = divisor(begin+i)
    
    if begin == 1:
        answer[0] = 0
    
    return answer