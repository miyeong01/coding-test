# prices : 초 단위로 기록된 주식가격에 담긴 배열
# 가격이 떨어지지 않은 기간은 몇 초인가 

def solution(prices):
    answer = []
    
    
    for i in range(len(prices)-1):
        count = 0
        for j in range(i+1, len(prices)):
            count += 1
            
            if prices[i] > prices[j]:
                break
                
        answer.append(count)
    
    answer.append(0)
                
    return answer
            