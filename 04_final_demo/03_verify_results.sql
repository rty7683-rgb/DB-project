-- SQL Developer에서 한 문장씩 실행 (읽기 전용).
-- 1. 사전 준비된 테스트 데이터
SELECT COUNT(*) AS test_count, SUM(actual_label) AS delayed_count FROM TEST_DATA;

-- 2. 방금 전체 6,952건 COMMIT한 직후 실행.
-- 콘솔 result_id 시작/끝과 비교: 최근 6,952개 결과를 조회한다.
SELECT COUNT(*) AS latest_count, COUNT(DISTINCT flight_id) AS unique_flights,
       MIN(result_id) AS first_id, MAX(result_id) AS last_id
FROM (
    SELECT result_id, flight_id FROM MODEL_RESULT
    ORDER BY result_id DESC FETCH FIRST 6952 ROWS ONLY
);

-- 3. 가장 최근 저장된 20건의 상세 결과
SELECT mr.result_id, f.flight_number, f.scheduled_datetime,
       mr.model_name, mr.prediction_time, mr.delay_probability,
       mr.predicted_label, mr.actual_label, mr.created_at
FROM MODEL_RESULT mr JOIN FLIGHT f ON f.flight_id = mr.flight_id
ORDER BY mr.result_id DESC FETCH FIRST 20 ROWS ONLY;

-- 4. 방금 전체 시연 결과의 예측/실제 라벨 분포
SELECT predicted_label, actual_label, COUNT(*) AS row_count
FROM (
    SELECT predicted_label, actual_label FROM MODEL_RESULT
    ORDER BY result_id DESC FETCH FIRST 6952 ROWS ONLY
)
GROUP BY predicted_label, actual_label
ORDER BY predicted_label, actual_label;

-- 참고: 과거 실행 결과까지 포함한 전체 누적 건수
SELECT COUNT(*) AS total_result_count FROM MODEL_RESULT;
