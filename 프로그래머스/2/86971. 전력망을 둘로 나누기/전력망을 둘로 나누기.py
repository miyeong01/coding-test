# n개의 송전탑이 전선을 통해 하나의 트리 형태로 연결되어 있음.
# 이 전선들 중 하나를 끊어서 현재의 전력망 네트워크를 2개로 분할하려고 함.
# 두 전력망이 갖게 되는 송전탑의 개수를 최대한 비슷하게 맞추고자 함.
# n : 송전탑의 개수
# wires : 전선 정보
# 두 전력망이 가지고 있는 송전탑 개수의 차이(절대값) 출력 

from collections import deque

def solution(n, wires):
    
    tree = [[0] * n for _ in range(n)]
    
    for wire in wires: # 전선들을 모두 연결시켜놓음.
        i = wire[0] - 1
        j = wire[1] - 1
        
        tree[i][j] = 1
        tree[j][i] = 1
    
    answer = n
        
    # 완전탐색 : 하나씩 끊어보기
    for wire in wires:
        i = wire[0] - 1
        j = wire[1] - 1
        
        # 전선 끊기
        tree[i][j] = 0
        tree[j][i] = 0
        
        # BFS로 연결된 송전탑 개수 구하기 
        q = deque([i]) # 방문할 송전탑 대기열
        visited = [0] * n # 방문한 송전탑인지 확인
        visited[i] = 1
        count = 1 # 방문한 송전탑의 개수
        
        while q:
            cur = q.popleft()
            
            for k in range(n):
                if tree[cur][k] == 1 and visited[k] == 0:
                    q.append(k)
                    visited[k] = 1
                    count += 1
                    
        answer = min(answer, abs(count - (n-count)))
        
        # 전선 다시 연결하기
        tree[i][j] = 1
        tree[j][i] = 1
    
    return answer