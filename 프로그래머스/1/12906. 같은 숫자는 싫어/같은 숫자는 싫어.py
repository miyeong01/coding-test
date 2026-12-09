# 배열 arr에서 연속적으로 나타나는 숫자는 하나만 남기고 전부 제거
# 제거된 후 남은 수들을 반환할 때 순서 유지

def solution(arr):
    answer = [arr[0]]
    
    for i in range(1, len(arr)):
        if answer[-1] != arr[i]:
            answer.append(arr[i])
            
    return answer