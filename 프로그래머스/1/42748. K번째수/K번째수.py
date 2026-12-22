# 배열의 i번째 숫자부터 j번째 숫자까지 자르고 정렬했을 때, k번째에 있는 수 구하기 
# commands : [i, j, k]를 원소로 가진 2차원 배열
# 모든 연산을 적용했을 때 나온 결과를 배열에 담아 출력 

def solution(array, commands):
    answer = []
    
    for command in commands:
        start = command[0] - 1
        end = command[1] - 1
        idx = command[2] - 1
        
        sorted_command = sorted(array[start:end+1])
        answer.append(sorted_command[idx])
        
    return answer
    