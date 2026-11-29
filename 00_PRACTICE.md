# 팀원 개인 연습 — GitHub 사용 불필요

[← 발표 시작](00_START.md)

1. 전달받은 DB-project-practice.zip 압축을 풀고 PyCharm에서 DB-project 폴더를 Open 합니다.
2. 00_START.md를 열고 자신의 파트 링크를 클릭합니다. Markdown 미리보기 또는 왼쪽 탐색기에서 같은 경로의 파일을 선택합니다.
3. 자기 파트 README의 설명 순서와 Ctrl+F 검색어를 따라 발표를 연습합니다.
4. 집에 Oracle이 없으면 DB 관련 Python·SQL을 실행하지 않아도 됩니다. CREATE/DROP/복원은 실행하지 않습니다.
5. 모델링 담당은 원본 노트북의 저장된 출력을 확인하고, 별도 Python 3.13 환경에 requirements-modeling.txt를 설치했다면 아래 오프라인 예측을 연습할 수 있습니다.

```bash
python 04_final_demo/00_practice_offline.py
```

오프라인 예측은 CSV에서 저장 모델을 적용할 뿐, DB 조회나 INSERT를 수행하지 않습니다. 실제 3단계 시연과 혼동하지 마세요. 팀원 모두 Oracle을 새로 설치할 필요는 없습니다. 발표 PC에서 공동 리허설로 SQL Developer와 실제 시연을 연습합니다.

ZIP에는 소스, 원본 CSV, DB 추출 CSV, 최종 학습 CSV, pkl, 원본 모델 노트북 및 안내서만 포함합니다. 비밀번호, API 인증키, 가상환경, Docker 데이터, Git 기록은 전달하지 않습니다. 팀 프로젝트 자료이므로 외부 공개하지 않습니다.
