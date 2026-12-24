# 한자리 숫자가 적힌 종이 조각을 붙여 소수를 몇 개 만들 수 있는지 알아내기
# numbers : 각 종이 조각에 적힌 숫자가 적힌 문자열

from itertools import permutations

def solution(numbers):
    p = set()
    
    for i in range(1, len(numbers)+1):
        for j in permutations(numbers, i):
            p.add(int(''.join(j)))
            
    answer = 0
    for x in p:
        if x < 2:
            continue
        
        for k in range(2, int(x**0.5)+1):
            if x % k == 0:
                break
        else:
            answer += 1
    
    return answer