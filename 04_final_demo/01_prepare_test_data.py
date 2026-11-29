"""3단계 사전 준비: 실제 학습 CSV의 Test Data를 Oracle에 보존.
기존 6개 테이블은 변경하지 않는다. 동일 데이터 재실행은 건너뛴다.
"""
from pathlib import Path
import hashlib
import sys
import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "02_preprocessing"))
from db_config import connect

CSV = ROOT / "03_modeling/flight_preprocessed_final.csv"
MODEL = ROOT / "03_modeling/best_flight_delay_model.pkl"
FEATURES = [
    "airline_code", "regular_type", "hour", "weekday", "is_weekend", "month",
    "departure_count_60m", "temperature", "humidity", "rainfall", "visibility",
    "pressure", "wind_speed", "wind_direction_sin", "wind_direction_cos"
]
# 모델 입력 순서: airline_encoded가 원래 airline_code의 LabelEncoder 결과
COLUMNS = ["test_no", "flight_id", "scheduled_datetime", "airline_code",
           "airline_encoded", *FEATURES[1:], "actual_label", "csv_sha256", "model_sha256"]
DDL = """
CREATE TABLE TEST_DATA (
    test_no NUMBER PRIMARY KEY,
    flight_id VARCHAR2(50) NOT NULL UNIQUE REFERENCES FLIGHT(flight_id),
    scheduled_datetime TIMESTAMP NOT NULL,
    airline_code VARCHAR2(10) NOT NULL,
    airline_encoded NUMBER NOT NULL,
    regular_type NUMBER NOT NULL,
    hour NUMBER NOT NULL,
    weekday NUMBER NOT NULL,
    is_weekend NUMBER NOT NULL,
    month NUMBER NOT NULL,
    departure_count_60m NUMBER NOT NULL,
    temperature BINARY_DOUBLE NOT NULL,
    humidity BINARY_DOUBLE NOT NULL,
    rainfall BINARY_DOUBLE NOT NULL,
    visibility BINARY_DOUBLE NOT NULL,
    pressure BINARY_DOUBLE NOT NULL,
    wind_speed BINARY_DOUBLE NOT NULL,
    wind_direction_sin BINARY_DOUBLE NOT NULL,
    wind_direction_cos BINARY_DOUBLE NOT NULL,
    actual_label NUMBER(1) NOT NULL CHECK (actual_label IN (0,1)),
    csv_sha256 VARCHAR2(64) NOT NULL,
    model_sha256 VARCHAR2(64) NOT NULL
)
"""

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def load_test():
    df = pd.read_csv(CSV)
    df["scheduled_datetime"] = pd.to_datetime(df["scheduled_datetime"], errors="raise")
    # 원본 학습 코드와 같은 정렬 및 인덱스 재설정
    df = df.sort_values("scheduled_datetime").reset_index(drop=True)
    if len(df) != 34760 or df["flight_id"].duplicated().any():
        raise ValueError("학습 CSV 행수 또는 항공편 ID 중복을 확인하세요.")
    if df[["flight_id", "scheduled_datetime", "delay_target", *FEATURES]].isna().any().any():
        raise ValueError("학습 CSV에 필수값 결측이 있습니다.")
    if not df["delay_target"].isin([0, 1]).all():
        raise ValueError("실제 라벨이 0/1이 아닙니다.")
    # 학습 당시와 동일하게 전체 CSV에 fit하여 인코딩 복원 (새 모델 학습 아님).
    df["airline_encoded"] = LabelEncoder().fit_transform(df["airline_code"].astype(str))
    test = df.iloc[int(len(df) * 0.8):].copy()
    if test["delay_target"].value_counts().to_dict() != {0: 6016, 1: 936}:
        raise ValueError("기존 모델 평가 당시 Test Data 분포와 다릅니다.")
    num = test[["airline_encoded", *FEATURES[1:]]].to_numpy(dtype=float)
    if not np.isfinite(num).all():
        raise ValueError("모델 입력에 비정상 수치가 있습니다.")
    csv_hash, model_hash = digest(CSV), digest(MODEL)
    rows = []
    for i, rec in enumerate(test.to_dict("records"), 1):
        ints = [int(rec[c]) for c in FEATURES[1:7]]
        if any(v != rec[c] for v, c in zip(ints, FEATURES[1:7])):
            raise ValueError("정수 피처에 소수값이 있습니다.")
        rows.append((i, str(rec["flight_id"]), rec["scheduled_datetime"].to_pydatetime(),
                     str(rec["airline_code"]), int(rec["airline_encoded"]),
                     *ints, *[float(rec[c]) for c in FEATURES[7:]],
                     int(rec["delay_target"]), csv_hash, model_hash))
    print("학습 CSV:", len(df), "/ Test:", len(rows))
    print("CSV SHA-256:", csv_hash)
    print("Model SHA-256:", model_hash)
    return rows

def main():
    rows = load_test()
    with connect() as con, con.cursor() as cur:
        # 기존 DB 재가동 후 실제 원본 데이터가 유지됐는지 확인
        for table, expected in [("AIRLINE",109), ("FLIGHT",34776),
                                ("FLIGHT_OPERATION",34776), ("FLIGHT_WEATHER",34776),
                                ("WEATHER",5986)]:
            cur.execute(f"SELECT COUNT(*) FROM {table}")
            count = cur.fetchone()[0]
            print(table, count)
            if count != expected:
                raise RuntimeError(f"{table}: 기존 시연 DB 건수 {expected}와 다릅니다.")
        cur.execute("""SELECT f.flight_id, f.scheduled_datetime, f.airline_code,
                              fo.delay_code
                       FROM FLIGHT f JOIN FLIGHT_OPERATION fo ON fo.flight_id=f.flight_id""")
        db = {r[0]: (r[1], r[2], str(r[3])) for r in cur}
        mismatches = [r[1] for r in rows
                      if db.get(r[1]) != (r[2], r[3], str(r[-3]))]
        if mismatches:
            raise RuntimeError(f"FLIGHT/OPERATION과 불일치: {len(mismatches)}건, 예시 {mismatches[:5]}")
        print("Test 항공편 ID, 시각, 항공사, 실제 라벨: DB와 일치", len(rows))
        cur.execute("SELECT COUNT(*) FROM user_tables WHERE table_name='TEST_DATA'")
        if cur.fetchone()[0] == 0:
            cur.execute(DDL)
            print("TEST_DATA 테이블 생성")
        cols = ", ".join(COLUMNS)
        try:
            cur.execute("LOCK TABLE TEST_DATA IN EXCLUSIVE MODE NOWAIT")
            cur.execute(f"SELECT {cols} FROM TEST_DATA ORDER BY test_no")
            existing = cur.fetchall()
            if existing:
                if existing != rows:
                    raise RuntimeError("기존 TEST_DATA가 학습 CSV와 다릅니다. 자동 삭제/갱신하지 않습니다.")
                print("이미 동일한 TEST_DATA가 적재되어 있습니다.")
            else:
                binds = ", ".join(f":{i}" for i in range(1,len(COLUMNS)+1))
                sql = f"INSERT INTO TEST_DATA ({cols}) VALUES ({binds})"
                for i in range(0, len(rows), 500):
                    cur.executemany(sql, rows[i:i+500])
            cur.execute("SELECT COUNT(*), SUM(actual_label) FROM TEST_DATA")
            count, delayed = cur.fetchone()
            if (count, delayed) != (6952, 936):
                raise RuntimeError("TEST_DATA 적재 건수 검증 실패")
            con.commit()
        except Exception:
            con.rollback()
            raise
        print("TEST_DATA 준비 완료:", count, "정상:", count-delayed, "지연:", delayed)

if __name__ == "__main__":
    main()
