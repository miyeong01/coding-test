# 최소 필요 피로도 : 각 던전마다 탐험을 시작하기 위해 필요한 피로도
# 소모 피로도 : 던전 탐험을 마쳤을 때 소모되는 피로도
# k : 유저의 현재 피로도
# dungeons : 각 던전별 ["최소 필요 피로도", "소모 피로도"]
# 유저가 탐험할 수 있는 최대 던전 수 출력

from itertools import permutations

def solution(k, dungeons):
    answer = 0 # 유저가 탐험할 수 있는 최대 던전 수
    
    for i in range(len(dungeons), 0, -1):
        for p in permutations(dungeons, i):
            current = k # 현재 피로도
            for j in range(len(p)):
                if p[j][0] <= current:
                    current -= p[j][1]
                else:
                    break
            else:
                return i
    else:
        return 0            