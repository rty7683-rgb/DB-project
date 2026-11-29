-- 실제 예측 코드 구현 후 실행. 읽기 전용.
SELECT COUNT(*) AS result_count FROM MODEL_RESULT;

SELECT mr.result_id, f.flight_number, f.scheduled_datetime,
       mr.model_name, mr.prediction_time, mr.delay_probability,
       mr.predicted_label, mr.actual_label, mr.created_at
FROM MODEL_RESULT mr
JOIN FLIGHT f ON f.flight_id = mr.flight_id
ORDER BY mr.created_at DESC, mr.result_id DESC
FETCH FIRST 20 ROWS ONLY;

SELECT predicted_label, actual_label, COUNT(*) AS row_count
FROM MODEL_RESULT
GROUP BY predicted_label, actual_label
ORDER BY predicted_label, actual_label;
