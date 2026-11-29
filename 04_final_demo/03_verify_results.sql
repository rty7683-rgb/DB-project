-- SQL Developer Worksheet에서 문장별 실행 (읽기 전용)
SELECT COUNT(*) AS test_count, SUM(actual_label) AS delayed_count FROM TEST_DATA;
SELECT * FROM TEST_DATA ORDER BY test_no FETCH FIRST 5 ROWS ONLY;
SELECT COUNT(*) AS result_count FROM MODEL_RESULT;

SELECT mr.result_id, f.flight_number, f.scheduled_datetime,
       mr.model_name, mr.prediction_time, mr.delay_probability,
       mr.predicted_label, mr.actual_label, mr.created_at
FROM MODEL_RESULT mr
JOIN FLIGHT f ON f.flight_id = mr.flight_id
ORDER BY mr.result_id DESC
FETCH FIRST 20 ROWS ONLY;

-- 결과가 누적된 경우에는 이번 실행의 result_id 범위로 WHERE 조건을 추가
SELECT predicted_label, actual_label, COUNT(*) AS row_count
FROM MODEL_RESULT
GROUP BY predicted_label, actual_label
ORDER BY predicted_label, actual_label;
