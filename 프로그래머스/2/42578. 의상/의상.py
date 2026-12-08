# 각 종류별로 최대 1가지 의상만 착용 가능
# 착용한 의상의 일부가 겹쳐도 다른 게 안 겹치거나 추가로 더 입으면 서로 다른 방법으로 옷 착용
# clothes : 코니가 가진 의상들
# 서로 다른 옷의 조합의 수 출력 

def solution(clothes):
    clothes_dict = {}
    
    for cloth in clothes:
        if cloth[1] in clothes_dict:
            clothes_dict[cloth[1]] += 1
        else:
            clothes_dict[cloth[1]] = 1
            
    answer = 1
    for v in clothes_dict.values():
        answer *= (v+1)
        
    return answer - 1
    