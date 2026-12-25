# answers : 1번 문제부터 마지막 문제까지의 정답이 순서대로 들은 배열
# 가장 많은 문제를 맞힌 사람 출력 

def solution(answers):
    
    first = [1, 2, 3, 4, 5]
    second = [2, 1, 2, 3, 2, 4, 2, 5]
    third = [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]
    
    idx = 0 # answers 인덱스
    right = {"1" : 0, "2" : 0, "3" : 0} # 맞은 개수
    
    while idx < len(answers):
        # idx에서 수포자 길이 나눠서 나온 나머지 인덱스로 비교해야됨.
        if first[idx % len(first)] == answers[idx]:
            right["1"] += 1
        
        if second[idx % len(second)] == answers[idx]:
            right["2"] += 1
            
        if third[idx % len(third)] == answers[idx]:
            right["3"] += 1
        
        idx += 1
    
    max_right = max(right.values())
    answer = []
    
    for person, r in right.items():
        if r == max_right:
            answer.append(int(person))
    
    return answer
