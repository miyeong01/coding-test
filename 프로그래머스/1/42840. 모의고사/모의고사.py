# answers : 1번 문제부터 마지막 문제까지의 정답이 순서대로 들은 배열
# 가장 많은 문제를 맞힌 사람 출력 

def solution(answers):
    
    patterns = [
        [1, 2, 3, 4, 5],
        [2, 1, 2, 3, 2, 4, 2, 5],
        [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]
    ]
    
    right = [0, 0, 0] # 맞은 개수
    
    for idx, answer in enumerate(answers):
        for i, pattern in enumerate(patterns):
            if pattern[idx % len(pattern)] == answer:
                right[i] += 1
                
    max_right = max(right)
    
    return [i+1 for i, r in enumerate(right) if r == max_right]