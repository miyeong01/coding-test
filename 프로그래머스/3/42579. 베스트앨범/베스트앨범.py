# 장르 별로 가장 많이 재생된 노래를 두 개씩 모아 베스트 앨범 출시
# 속한 노래가 많이 재생된 장르를 먼저 수록
# 장르 내에서 많이 재생된 노래를 먼저 수록
# 재생 횟수가 같으면 고유 번호가 낮은 노래를 먼저 수록
# genres : 노래의 장르를 나타내는 문자열 배열
# plays : 노래별 재생 횟수를 나타내는 정수 배열
# 베스트 앨범에 들어갈 노래의 고유 번호를 순서대로 출력 

def solution(genres, plays):
    song = {}
    for i in range(len(genres)):
        if genres[i] in song:
            song[genres[i]][0] += plays[i]
            song[genres[i]].append(i)
        else:
            song[genres[i]] = [plays[i], i]
            
    song = sorted(song.values(), key = lambda x:x[0], reverse=True)
    
    answer = []
    for s in song:
        ranked = sorted(s[1:], key = lambda x:plays[x], reverse=True)
        answer.extend(ranked[:2])
    
    return answer