# 각 기능은 진도가 100%일 때 서비스에 반영 가능
# 뒤에 있는 게 앞에 있는 거보다 먼저 개발될 수 있고,
# 이때 뒤에 있는 건 앞에 있는 게 배포될 때 함께 배포됨.
# progresses : 먼저 배포되어야 하는 순서대로 작업의 진도가 적힌 정수 배열
# speeds : 각 작업의 개발 속도가 적힌 정수 배열
# 각 배포마다 몇 개의 기능이 배포되는지 출력


def solution(progresses, speeds):
    days = [] # 작업 며칠 걸리는지
    for i in range(len(progresses)):
        if ((100 - progresses[i]) % speeds[i]) == 0:
            day = (100 - progresses[i]) // speeds[i]
        else:
            day = (100 - progresses[i]) // speeds[i] + 1
        days.append(day)
    
    answer = []
    stack = []
    count = 0
    for day in days:
        if not stack:
            stack.append(day)
            count += 1
        else:
            if stack[0] < day:
                answer.append(count)
                stack = [day]
                count = 1
            else:
                stack.append(day)
                count += 1
    
    answer.append(count)
                
    return answer
                