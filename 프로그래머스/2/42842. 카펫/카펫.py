# 중앙에는 노란색으로 칠해져 있고 테두리 1줄은 갈색으로 칠해져 있는 격자 모양 카펫
# Leo가 본 카펫에서 갈색 격자의 수 brown, 노란색 격자의 수 yellow가 매개변수로 주어질 때
# 카펫의 가로, 세로 크기를 순서대로 배열에 담아 출력 
# 가로는 세로랑 같거나 세로보다 길다.

def solution(brown, yellow):
    size = brown + yellow
    
    for i in range(3, int(size**0.5)+1):
        if size % i == 0:
            w = size // i
            h = i
            
            if (w-2) * (h-2) == yellow:
                return [w, h]