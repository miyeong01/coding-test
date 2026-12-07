# 단 한 명의 선수를 제외하고는 모든 선수가 마라톤 완주
# participant : 마라톤에 참여한 선수들의 이름이 담긴 배열
# completion : 완주한 선수들의 이름이 담긴 배열 

def solution(participant, completion):
    participant.sort()
    completion.sort()
    
    for i in range(len(participant)-1):
        if participant[i] != completion[i]:
            return participant[i]
    else:
        return participant[-1]
    