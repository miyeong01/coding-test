-- 코드를 작성해주세요
-- Python이나 C# 스킬을 가진 개발자 정보 조회
-- 개발자 ID, 이메일, 이름, 성 조회
-- ID 오름차순

SELECT DISTINCT ID, EMAIL, FIRST_NAME, LAST_NAME
FROM SKILLCODES AS S
JOIN DEVELOPERS AS D
ON (S.CODE & D.SKILL_CODE) > 0
WHERE NAME IN ('Python', 'C#')
ORDER BY ID ASC;