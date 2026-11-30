# 미사일을 최소로 사용해서 모든 폭격 미사일을 요격하려 함.
# A 나라가 발사한 폭격 미사일은 x축에 평행한 직선 형태의 모양, 개구간을 나타내는 정수 쌍 (s,e) 형태
# B 나라는 특정 x좌표에서 y축에 수평이 되도록 발사
# 발사된 미사일은 해당 x좌표에 걸쳐있는 모든 폭격 미사일을 관통하여 한 번에 요격 가능
# 단, (s, e)로 표현되는 폭격 미사일은 s와 e에서 발사하는 요격 미사일로는 요격 X
# targets : 각 폭격 미사일의 x좌표 범위 목록
# 모든 폭격 미사일을 요격하기 위해 필요한 요격 미사일의 수의 최솟값 출력 

def solution(targets):
    targets.sort(key=lambda x:x[1])
    
    answer = 0 # 필요한 요격 미사일 수의 최솟값
    end = -1 # 마지막 요격의 기준이 되는 끝점
    for s, e in targets:
        if s >= end:
            answer += 1
            end = e
    
    return answer