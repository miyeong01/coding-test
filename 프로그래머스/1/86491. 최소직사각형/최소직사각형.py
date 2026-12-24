# sizes : 모든 명함의 가로 길이와 세로 길이를 나타내는 2차원 배열
# 모든 명함을 수납할 수 있는 가장 작은 지갑을 만들 때, 지갑의 크기 출력

def solution(sizes):
    max_w = 0
    max_h = 0
    
    for size in sizes:
        w = size[0]
        h = size[1]
        
        if w < h:
            size[0] = h
            size[1] = w
        
        if max_w < size[0]:
            max_w = size[0]
        
        if max_h < size[1]:
            max_h = size[1]
    
    return max_w * max_h
        
    