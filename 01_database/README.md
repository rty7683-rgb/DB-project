# 팀원 A — 1단계 DB 설계 및 적재 (4분)

**발표 순서**
1. data/ 폴더의 원본 운항·기상 CSV를 열어 컬럼 설명.
2. 01_create_tables.sql: 6개 테이블과 PK/FK 설명 (실행하지 않음).
3. SQL Developer AIRPORT → 테이블 → FLIGHT / WEATHER / FLIGHT_WEATHER 구조 확인.
4. collection/collector_core.py: API 수집 및 CSV 저장 방식 설명. 실제 비밀번호나 API 키는 보여주지 않음.
5. 02_restore_snapshot.py: 기존 Oracle JOIN 추출 CSV를 이용하여 현재 시연 DB를 복원한 코드 설명. 원본 CSV 최초 적재 코드와는 다르다. 빈 DB에서만 실행 가능하므로 발표 중 실행 금지.
6. 03_verify.sql: SELECT 건수 및 샘플 행을 SQL Worksheet에서 실행 (각 SQL 선택 후 Ctrl+Enter).

기존 검증 건수: AIRLINE 109 / FLIGHT 34776 / FLIGHT_OPERATION 34776 / FLIGHT_WEATHER 34776 / WEATHER 5986 / MODEL_RESULT 0 (예측 전). 
DB를 새로 만들거나 초기화할 필요 없음. 이전 샘플 SQL 및 원본 DROP 포함 SQL은 backup-before-final-demo 브랜치에 있다.
