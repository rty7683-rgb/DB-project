# 3단계 실제 시연 (모델 담당 중심)

**발표 전 1회 준비 (기존 DB/모델/CSV 유지):**

```bash
cd /workspaces/DB-project
.venv-model/bin/python 04_final_demo/01_prepare_test_data.py
```

학습 CSV 34,760건을 원본 코드와 동일하게 시간순 정렬·80:20 분할하고, LabelEncoder를 전체 CSV에 동일하게 fit한다. Test 6,952건(정상 6,016/지연 936)을 기존 FLIGHT와 대조한 뒤 TEST_DATA 테이블에 저장한다. 항공사 원래 코드와 인코딩된 수치, 15개 모델 피처, 실제 라벨, 출처 해시를 보존한다. 기존 6개 테이블은 변경하지 않는다. 동일 데이터 재실행은 건너뛴다. 이는 과거 테스트 데이터 재현용이며 실시간 운항 예측이 아니다.

**리허설 (20건 INSERT 후 ROLLBACK, 기존 결과 유지):**

```bash
.venv-model/bin/python 04_final_demo/02_predict_and_save.py --limit 20 --rollback
```

**발표 본 시연 (실제 저장):**

```bash
.venv-model/bin/python 04_final_demo/02_predict_and_save.py
```

1. 기존 pkl 로딩 (재학습 없음)
2. TEST_DATA에서 fetchone()으로 한 건씩 조회
3. 15개 피처 DataFrame을 모델에 적용, 지연확률과 예측 라벨을 변수에 저장 (0.55 기준)
4. 기존 MODEL_RESULT에 INSERT, 전건 처리 후 COMMIT
5. SQL Developer에서 03_verify_results.sql 문장별 실행. 콘솔에 출력된 result_id 시작/끝 범위를 조회하면 이번 실행 결과만 확인 가능.

기본값은 전체 6,952건 처리. --limit N은 일부 건수 연습용이며, --rollback을 빼면 실제 저장된다. 리허설에서 전체 처리 시간을 측정하고 발표 시간에 맞춰 실행한다. 재실행마다 기존 결과를 보존하고 새 result_id를 부여하므로 전체 테이블 COUNT는 누적될 수 있다.

기대 성능(전체): Accuracy 0.62 / 지연 Precision 0.18 / Recall 0.50 / F1 0.26 / ROC-AUC 0.60134 (기존 Codespaces 출력). 새 DB 실행은 아직 검증 전. 모델 해시와 학습 CSV를 유지한다. 
