# prices : 초 단위로 기록된 주식가격에 담긴 배열
# 가격이 떨어지지 않은 기간은 몇 초인가 

def solution(prices):
    answer = [0] * len(prices)
    stack = []
    
    for i in range(len(prices)):
        while stack and prices[stack[-1]] > prices[i]:
            idx = stack.pop()
            answer[idx] = i - idx
            
        stack.append(i)
        
    for s in stack:
        answer[s] = len(prices) - s - 1
        
    return answer