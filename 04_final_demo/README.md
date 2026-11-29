# 3단계 실제 시연 (4분)

**예측 실행 코드는 다음 작업에서 구현·검증 예정. 현재 이 폴더는 시연 순서와 결과 확인 SQL만 포함한다.**

1. 학습 CSV 및 모델 해시·버전 확인, 저장 모델 로딩 및 실제 성능 재현.
2. 원본 학습 CSV와 같은 정렬/80:20 분할로 Test 6,952건과 항공사 인코딩 복원 (동일 예정시각 분할 경계의 정확한 ID 확인 필요).
3. 기존 DB의 FLIGHT와 항공편 ID 일치 확인, 학습 당시 15개 피처를 보존하는 Test Data 테이블 준비.
4. Python에서 DB Test Data 한 건씩 조회 → predict_proba → 0.55 임계값으로 예측 → MODEL_RESULT INSERT 및 COMMIT.
5. SQL Developer에서 03_verify_results.sql을 문장별 실행하여 저장 확인.

기존 6개 테이블과 데이터는 유지한다. 실제 모델 학습은 발표 중 반복하지 않는다. 현재 MODEL_RESULT가 비어 있는 것은 정상이다.
