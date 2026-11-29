# 발표 시작 — 인천공항 국제선 여객 출발 지연 예측

**이 파일 하나에서 발표를 시작하세요.** Codespaces에서 이 파일을 열고 **Ctrl+Shift+V**로 Markdown 미리보기를 열면 아래 링크를 클릭할 수 있습니다. 링크가 편집기로 이동하면 미리보기 탭을 다시 선택하세요. 링크가 작동하지 않으면 왼쪽 탐색기에서 같은 경로의 파일을 클릭하면 됩니다. PyCharm에서도 같은 폴더 구조로 연습합니다.

## 발표 전 5분 — 환경 담당자만

기존 upgraded trout Codespaces를 브라우저로 열고 터미널에서 아래 한 줄 실행:

```bash
bash 00_prepare.sh
```

Oracle 비밀번호를 입력하고 준비 확인 메시지를 기다린 뒤, SQL Developer 왼쪽 AIRPORT 연결을 확인합니다. 이전 검증: 전체 6,952건 예측·COMMIT 29.61초 (비밀번호 입력 포함). 실전 시간은 달라질 수 있습니다. 브라우저 자동 번역은 끕니다.

## 발표자 순서 (15분)

| 시간 | 담당 | 클릭하여 열기 |
|---|---|---|
| 0~4분 | DB 설계·적재 담당 | [① DB 담당 발표 순서](01_database/README.md) |
| 4~7분 | DB 연동·전처리 담당 | [② 전처리 담당 발표 순서](02_preprocessing/README.md) |
| 7~10분 | 모델링 담당 | [③ 모델 담당 발표 순서](03_modeling/README.md) |
| 10~14분 | 최종 시연 담당 (모델 담당 권장) | [④ 최종 시연 발표 순서](04_final_demo/README.md) |
| 14~15분 | 전체 | 마무리 및 질문 |

## ① DB 담당: 클릭 순서

[원본 운항 CSV](01_database/data/flight_closing_all%281%29.csv) → [원본 기상 CSV](01_database/data/weather_all%281%29.csv) → [테이블 생성 SQL](01_database/01_create_tables.sql) → SQL Developer 테이블 구조 → [데이터 복원 코드](01_database/02_restore_snapshot.py) → [실제 SELECT SQL](01_database/03_verify.sql)

수집 코드가 질문으로 나오면 [API 수집 코드](01_database/collection/collector_core.py)를 보여줍니다. CREATE TABLE과 복원 코드는 설명만 하고 재실행하지 않습니다.

## ② 전처리 담당: 클릭 순서

[DB 설정](02_preprocessing/db_config.py) → [DB 접속](02_preprocessing/01_connect.py) → [JOIN 및 DataFrame 추출](02_preprocessing/02_export_from_oracle.py) → [DB 추출 CSV](01_database/data/model_raw_from_oracle.csv) → [전처리](02_preprocessing/03_preprocess.py) → [최종 전처리 CSV](03_modeling/flight_preprocessed_final.csv)

## ③ 모델링 담당: 클릭 순서

[모델 학습 Python 코드](03_modeling/01_modeling.py) → [원본 노트북과 저장된 실행 결과](03_modeling/02_modeling_original.ipynb) → 탐색기에서 03_modeling/best_flight_delay_model.pkl 파일 존재 확인.

노트북 렌더링이 안 되면 [모델 담당 발표 순서 및 성능표](03_modeling/README.md)를 사용하세요. 재학습하지 않습니다.

## ④ 실제 시연 담당: 클릭 순서

[TEST_DATA 준비 코드](04_final_demo/01_prepare_test_data.py) → [예측 및 저장 코드](04_final_demo/02_predict_and_save.py) → 터미널 실행 → [SQL 결과 확인](04_final_demo/03_verify_results.sql)

```bash
.venv-model/bin/python 04_final_demo/02_predict_and_save.py
```

Oracle 비밀번호를 입력합니다. COMMIT 완료 건수와 result_id 시작/끝을 확인하고 SQL Developer에서 최근 전체 실행 6,952건과 상세 결과를 조회하세요. 기존 결과는 삭제하지 않습니다.

## 집에서 연습하는 팀원

[연습 방법](00_PRACTICE.md)을 읽고 ZIP을 압축 해제한 폴더를 PyCharm에서 열면 됩니다. GitHub 계정·Git 명령은 필요 없습니다. 집에 Oracle DB가 없다면 1·2단계는 코드 설명, 3단계는 오프라인 모델 예측만 연습합니다. 실제 DB INSERT/조회는 발표 환경에서 공동 리허설합니다.
