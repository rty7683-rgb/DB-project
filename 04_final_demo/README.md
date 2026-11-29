# ④ 저장 모델 실제 예측 및 DB 저장 — 4분

[← 발표 시작](../00_START.md)

| 시간 | 클릭하여 열기 | 설명할 내용 |
|---|---|---|
| 0:00~0:40 | [01_prepare_test_data.py](01_prepare_test_data.py) | 학습 당시와 같은 테스트 6,952건과 인코딩을 보존한 TEST_DATA를 사전 적재했다. |
| 0:40~1:35 | [02_predict_and_save.py](02_predict_and_save.py) | pickle.load, SQL_TEST, fetchone(), predict_proba, SQL_INSERT, commit. |
| 1:35~2:30 | 터미널 → 아래 본 시연 명령 | 실제 6,952건 예측 및 INSERT/COMMIT. |
| 2:30~4:00 | [03_verify_results.sql](03_verify_results.sql) → SQL Developer | 마지막 전체 실행 6,952건, 최신 상세 행, 예측·실제 라벨 확인. |

**발표 본 시연 (실제 저장):**
```bash
.venv-model/bin/python 04_final_demo/02_predict_and_save.py
```

### 설명 예시

“먼저 기존에 저장된 XGBoost 모델을 불러옵니다. TEST_DATA 테이블에서 fetchone으로 한 항공편씩 읽고, 실제 라벨을 제외한 15개 변수만 모델에 입력합니다. predict_proba로 지연 확률을 구하고 0.55 이상이면 DELAY, 미만이면 ONTIME으로 분류합니다. 원래 설계한 MODEL_RESULT에 INSERT한 뒤 모두 처리되면 COMMIT합니다. SQL Developer에서 방금 저장된 결과를 확인하겠습니다.”

**찾을 코드**: Ctrl+F → `pickle.load`, `reader.fetchone()`, `model.predict_proba`, `writer.execute(SQL_INSERT`, `con.commit()`.

첫 전체 실행 검증: 6,952건 / result_id 1~6952 / 29.61초(비밀번호 입력 포함). Accuracy 0.62, 지연 F1 0.26, ROC-AUC 0.60134. 결과는 실행마다 누적됩니다. 마지막 전체 실행 조회 SQL은 방금 전체 6,952건을 성공적으로 저장한 직후에 사용하고 콘솔의 result_id 범위와 비교합니다.

### 발표 전 참고 (본 시연에서 재적재 불필요)

TEST_DATA가 정상적으로 이미 적재되어 있습니다. 필요할 때만 준비 명령을 사용합니다.
```bash
.venv-model/bin/python 04_final_demo/01_prepare_test_data.py
```
20건 연습은 실제 INSERT 후 롤백합니다.
```bash
.venv-model/bin/python 04_final_demo/02_predict_and_save.py --limit 20 --rollback
```

발표 당일 SQL Developer에서 AIRPORT 연결 및 TEST_DATA를 확인하고, 코드 재학습이나 DB 초기화는 하지 않습니다. SQL 파일은 SQL Worksheet에 열거나 복사한 뒤 문장별 Ctrl+Enter로 실행합니다.
