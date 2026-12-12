# 모든 트럭이 다리를 건너려면 최소 몇 초가 걸리는지 알아야 함.
# 다리에는 트럭이 최대 bridge_length대 올라갈 수 있음.
# 다리는 weight 이하까지의 무게를 견딜 수 있음.
# 단, 다리에 완전히 오르지 않은 트럭의 무게는 무시
# truck_weights : 트럭 별 무게

from collections import deque

def solution(bridge_length, weight, truck_weights):
    second = 0
    ing = deque([0] * bridge_length)
    truck_weights = deque(truck_weights)
    current_weight = 0

    while sum(ing) > 0 or truck_weights:
        second += 1
        out = ing.popleft()
        current_weight -= out
        
        if truck_weights and current_weight + truck_weights[0] <= weight:
            ing.append(truck_weights[0])
            current_weight += truck_weights[0]
            truck_weights.popleft()
        else:
            ing.append(0)
    
    return second