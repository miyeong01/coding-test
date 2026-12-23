# H-Index : 어떤 과학자가 발표한 논문 n편 중, h번 이상 인용된 논문이 h편 이상이고 나머지 논문이 h번 이하 인용되었다면 h의 최댓값이 이 과학자의 H-Index
# 어느 과학자의 H-Index를 나타내는 값인 h를 구하고자 함. 
# citations : 어떤 과학자가 발표한 논문의 인용 횟수 

def solution(citations):
    n = len(citations)
    
    for i in range(n, -1, -1):        
        cnt = 0 # i번 이상 인용된 논문 개수
        for citation in citations:
            if i <= citation:
                cnt += 1
        if i <= cnt:
            return i