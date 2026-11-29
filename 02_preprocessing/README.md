# 팀원 B — 2단계 DB 접속 및 전처리 (3분)

1. db_config.py, 01_connect.py: Python oracledb 접속 설명.
2. 02_export_from_oracle.py: FLIGHT, FLIGHT_OPERATION, FLIGHT_WEATHER, WEATHER JOIN, fetchall → pandas DataFrame.
3. 03_preprocess.py: 정상/지연 라벨, 시간·기상 조건, 결측치 제거, 혼잡도 및 시간·풍향 파생변수 생성.
4. 03_modeling/flight_preprocessed_final.csv를 열고 34,760행, 19컬럼, 15개 모델 입력변수를 설명.

필요 시 저장소 루트에서 아래 순서로 실행:
```bash
source .venv/bin/activate
python 02_preprocessing/01_connect.py
python 02_preprocessing/02_export_from_oracle.py
python 02_preprocessing/03_preprocess.py
```
출력은 output/flight_preprocessed_demo.csv (학습 CSV 원본은 덮어쓰지 않는다).

03_preprocess.py는 수정된 학습 CSV와 동일하게 필터링 이후 ±30분 혼잡도를 계산하도록 시연용 재작성 코드를 정정했다. 확보한 Oracle 추출본과 학습 CSV를 flight_id 기준으로 대조한 결과 34,760행, 19컬럼 모두 일치(부동소수 허용오차 1e-8). 다만 동일 시간대 레코드 정렬 순서가 다를 수 있으므로 모델 재현은 원본 학습 CSV를 사용한다. 실제 Codespaces에서 수정 후 실행은 아직 검증 전이다.
