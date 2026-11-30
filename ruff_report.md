# greet.py Ruff 관문 기록

## AI 지시
도구: Perplexity Computer (GPT-6.2 Astra, 무료 플랜 사용 여부 미확인).
지시문: greet.py 하나를 만들어 줘. uv run greet.py Hee 는 Hello, Hee! 를 출력하고, 이름 인수가 없으면 Hello, world! 를 출력한다.

## Ruff 관문 기록
이 대화의 편집 도구에는 프로젝트 hook을 연결할 수 없어 pre-commit과 CI로 확인했다.
첫 작성 커밋 `8900b92`의 pre-commit 실제 출력이다. 잡힌 위반 없음. 같은 커밋의 Quality도 성공했다.
```text
ruff check...............................................................Passed
ruff format..............................................................Passed
```

## 사람 검수 코멘트
이름을 생략하면 world였지만, 공백 한 칸을 주면 이름 자리가 비어 보였다.
```text
$ uv run greet.py " "
Hello,  !
```
검수 요청: “앞뒤 공백 제거 후 비면 world”.

## 재작성 뒤 확인
`08b5915`에서 첫 인수의 앞뒤 공백을 지우고 빈 문자열만 world로 대체했다.
```text
$ uv run greet.py Hee
Hello, Hee!
$ uv run greet.py
Hello, world!
$ uv run greet.py " "
Hello, world!
$ uv run greet.py " Hee "
Hello, Hee!
$ uv run --locked ruff format --check
3 files already formatted
```
