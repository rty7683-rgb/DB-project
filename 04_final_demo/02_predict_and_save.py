"""3단계 실제 시연: 저장 모델 로딩 → DB에서 한 건씩 조회 → 예측 → DB 저장.
학습/CSV 읽기 없이 TEST_DATA에 보존된 학습 당시 피처를 사용한다.
기존 결과는 삭제하지 않는다. --rollback은 INSERT 후 커밋 없이 되돌리는 리허설용.
"""
from pathlib import Path
from datetime import timedelta
import argparse
import hashlib
import pickle
import sys
import time
import pandas as pd
from sklearn.metrics import classification_report, roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "02_preprocessing"))
from db_config import connect

MODEL = ROOT / "03_modeling/best_flight_delay_model.pkl"
FEATURES = [
    "airline_code", "regular_type", "hour", "weekday", "is_weekend", "month",
    "departure_count_60m", "temperature", "humidity", "rainfall", "visibility",
    "pressure", "wind_speed", "wind_direction_sin", "wind_direction_cos"
]
THRESHOLD = 0.55
MODEL_NAME = "XGBoost_weather_v2"
SQL_TEST = """
SELECT flight_id, scheduled_datetime, airline_encoded, regular_type,
       hour, weekday, is_weekend, month, departure_count_60m,
       temperature, humidity, rainfall, visibility, pressure, wind_speed,
       wind_direction_sin, wind_direction_cos, actual_label
FROM TEST_DATA WHERE test_no <= :limit ORDER BY test_no
"""
SQL_INSERT = """
INSERT INTO MODEL_RESULT
(result_id, flight_id, model_name, prediction_time, delay_probability,
 predicted_label, actual_label)
VALUES (:1, :2, :3, :4, :5, :6, :7)
"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=6952, help="리허설용 처리 건수 (기본 전체)")
    parser.add_argument("--rollback", action="store_true", help="INSERT 검증 후 롤백 (발표 본 시연은 사용하지 않음)")
    args = parser.parse_args()
    if not 1 <= args.limit <= 6952:
        parser.error("--limit은 1~6952 사이여야 합니다.")
    start = time.perf_counter()

    # 1. 저장해 둔 신뢰 가능한 팀원 모델 로딩 (재학습하지 않음)
    model_hash = hashlib.sha256(MODEL.read_bytes()).hexdigest()
    with MODEL.open("rb") as f:
        model = pickle.load(f)
    if model.get_booster().feature_names != FEATURES or list(model.classes_) != [0,1]:
        raise RuntimeError("학습 모델 피처 순서 또는 클래스가 일치하지 않습니다.")
    print("모델 로딩 성공:", type(model).__name__)
    print("입력변수:", len(FEATURES), "/ 임계값:", THRESHOLD)

    truth, probs, preds = [], [], []
    with connect() as con, con.cursor() as reader, con.cursor() as writer:
        writer.execute("""SELECT COUNT(*), SUM(actual_label),
                                 MIN(test_no), MAX(test_no),
                                 COUNT(DISTINCT model_sha256), MIN(model_sha256),
                                 COUNT(DISTINCT csv_sha256)
                          FROM TEST_DATA""")
        count, delayed, lo, hi, hashes, saved_hash, csv_hashes = writer.fetchone()
        if (count, delayed, lo, hi, hashes, saved_hash, csv_hashes) != (6952,936,1,6952,1,model_hash,1):
            raise RuntimeError("TEST_DATA 건수/분포/모델 해시가 다릅니다. 사전 준비를 확인하세요.")

        # 2. 한 건씩 SELECT/예측, 3. 원래 설계한 결과 테이블에 INSERT
        try:
            writer.execute("LOCK TABLE MODEL_RESULT IN EXCLUSIVE MODE NOWAIT")
            writer.execute("SELECT NVL(MAX(result_id),0) FROM MODEL_RESULT")
            first_id = int(writer.fetchone()[0]) + 1
            reader.arraysize = 1
            reader.prefetchrows = 1
            reader.execute(SQL_TEST, limit=args.limit)
            while True:
                row = reader.fetchone()
                if row is None:
                    break
                flight_id, scheduled, *values, actual = row
                X = pd.DataFrame([values], columns=FEATURES)
                prob = float(model.predict_proba(X)[0, 1])
                predicted = int(prob >= THRESHOLD)
                if not 0 <= prob <= 1:
                    raise ValueError("지연 확률이 유효하지 않습니다.")
                label = "DELAY" if predicted else "ONTIME"
                actual_label = "DELAY" if actual == 1 else "ONTIME"
                result_id = first_id + len(truth)
                # 예측 기준 시각 = 예정 출발 1시간 전; created_at은 실제 저장 시각.
                # DB NUMBER(5,4)에 저장할 때 확률은 반올림되지만 라벨은 원 확률로 결정.
                writer.execute(SQL_INSERT, (result_id, flight_id, MODEL_NAME,
                    scheduled - timedelta(hours=1), prob, label, actual_label))
                truth.append(int(actual))
                probs.append(prob)
                preds.append(predicted)
                n = len(truth)
                if n <= 5 or n % 500 == 0 or n == args.limit:
                    print(f"{n}/{args.limit} | {flight_id} | P(delay)={prob:.4f} | 예측={label} | 실제={actual_label}", flush=True)
            if len(truth) != args.limit:
                raise RuntimeError("예측 건수 불일치")
            last_id = first_id + len(truth) - 1
            writer.execute("SELECT COUNT(*) FROM MODEL_RESULT WHERE result_id BETWEEN :a AND :b", a=first_id,b=last_id)
            if writer.fetchone()[0] != len(truth):
                raise RuntimeError("결과 INSERT 건수 검증 실패")
            if args.rollback:
                con.rollback()
                print("리허설: INSERT 검증 성공, ROLLBACK 완료 (결과 미보존)")
            else:
                con.commit()
                print("COMMIT 완료:", len(truth), "건 / result_id:", first_id, "~", last_id)
                writer.execute("SELECT COUNT(*) FROM MODEL_RESULT WHERE result_id BETWEEN :a AND :b", a=first_id,b=last_id)
                print("커밋 후 저장 건수:", writer.fetchone()[0])
        except Exception:
            con.rollback()
            raise

    print(classification_report(truth, preds, labels=[0,1], zero_division=0))
    if len(set(truth)) == 2:
        print("ROC-AUC:", roc_auc_score(truth, probs))
    print(f"전체 소요 시간: {time.perf_counter()-start:.2f}초")

if __name__ == "__main__":
    main()
