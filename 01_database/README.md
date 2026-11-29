# ① DB 설계 및 데이터 적재 담당 — 4분

[← 발표 시작](../00_START.md)

| 시간 | 클릭하여 열기 | 설명할 내용 |
|---|---|---|
| 0:00~0:40 | [운항 CSV](data/flight_closing_all%281%29.csv), [기상 CSV](data/weather_all%281%29.csv) | 운항 마감 정보와 관측 기상정보를 수집했다. |
| 0:40~1:40 | [01_create_tables.sql](01_create_tables.sql) | AIRLINE, FLIGHT, WEATHER, FLIGHT_OPERATION, FLIGHT_WEATHER, MODEL_RESULT. PK로 식별하고 FK로 항공편과 기상 및 결과를 연결한다. |
| 1:40~2:10 | SQL Developer → AIRPORT → 테이블 → FLIGHT / FLIGHT_WEATHER | 실제 컬럼과 PK/FK를 보여준다. |
| 2:10~3:10 | [02_restore_snapshot.py](02_restore_snapshot.py) | 기존 Oracle JOIN 추출 CSV로 시연 DB를 복원했다. insert/executemany/commit을 설명한다. |
| 3:10~4:00 | [03_verify.sql](03_verify.sql) | SQL Worksheet에 SELECT만 실행하여 테이블 건수 및 실제 JOIN 결과를 보여준다. |

### 설명 예시

“인천공항의 국제선 여객 출발편과 기상 데이터를 수집했습니다. 항공사, 운항 스케줄, 실제 운항 상태, 기상 관측, 운항별 기상 매핑, 모델 결과를 여섯 테이블로 설계했습니다. FLIGHT_WEATHER가 항공편과 관측 기상을 연결하며 MODEL_RESULT는 항공편을 참조합니다. 현재 시연 환경은 기존 Oracle 추출 CSV를 사용해 복원한 상태입니다. 이 SELECT 결과에서 실제 적재 데이터를 확인할 수 있습니다.”

**찾을 코드**: Ctrl+F → `CREATE TABLE FLIGHT_WEATHER`, `FOREIGN KEY`, `executemany`, `con.commit()`.

**예상 건수**: AIRLINE 109 / FLIGHT 34,776 / FLIGHT_OPERATION 34,776 / FLIGHT_WEATHER 34,776 / WEATHER 5,986. 추가 TEST_DATA 6,952건. MODEL_RESULT는 실제 시연마다 누적됩니다(첫 전체 실행 6,952건).

추가 질문용: [수집 핵심 코드](collection/collector_core.py), [통합 운항 CSV](data/flight_project_all%281%29.csv), [도착 상세 CSV](data/arrival_detail_all%281%29.csv).

주의: 02_restore_snapshot.py는 원래 PyCharm 최초 적재 코드가 아닌 시연 환경 복구용 재작성 코드입니다. CREATE TABLE·복원·DROP·샘플 INSERT는 발표 중 실행하지 않습니다. 이전 원본 SQL은 백업 브랜치에 보존되어 있습니다.

[다음: ② 전처리](../02_preprocessing/README.md)
