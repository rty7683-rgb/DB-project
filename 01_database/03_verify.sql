-- 발표용 읽기 전용 SQL. SQL Worksheet에서 문장별 실행.
SELECT 'AIRLINE' AS table_name, COUNT(*) AS row_count FROM AIRLINE
UNION ALL SELECT 'FLIGHT', COUNT(*) FROM FLIGHT
UNION ALL SELECT 'FLIGHT_OPERATION', COUNT(*) FROM FLIGHT_OPERATION
UNION ALL SELECT 'FLIGHT_WEATHER', COUNT(*) FROM FLIGHT_WEATHER
UNION ALL SELECT 'WEATHER', COUNT(*) FROM WEATHER
UNION ALL SELECT 'MODEL_RESULT', COUNT(*) FROM MODEL_RESULT;

SELECT * FROM FLIGHT ORDER BY scheduled_datetime, flight_id
FETCH FIRST 10 ROWS ONLY;

SELECT f.flight_id, f.flight_number, a.airline_name,
       f.scheduled_datetime, fo.delay_code, w.temperature, w.rainfall,
       w.wind_speed, fw.prediction_time
FROM FLIGHT f
JOIN AIRLINE a ON f.airline_code = a.airline_code
JOIN FLIGHT_OPERATION fo ON f.flight_id = fo.flight_id
JOIN FLIGHT_WEATHER fw ON f.flight_id = fw.flight_id
JOIN WEATHER w ON fw.weather_id = w.weather_id
ORDER BY f.scheduled_datetime, f.flight_id
FETCH FIRST 10 ROWS ONLY;
