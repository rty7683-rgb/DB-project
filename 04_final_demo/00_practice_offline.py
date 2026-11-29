"""팀원 개인 연습용: CSV 기반 예측만 수행. 실제 DB 시연 아님."""
from pathlib import Path
import pickle
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report, roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
FEATURES = [
    "airline_code", "regular_type", "hour", "weekday", "is_weekend", "month",
    "departure_count_60m", "temperature", "humidity", "rainfall", "visibility",
    "pressure", "wind_speed", "wind_direction_sin", "wind_direction_cos"
]
def main():
    print("개인 연습: CSV 기반 예측 (DB 조회 및 저장 없음)")
    df = pd.read_csv(ROOT / "03_modeling/flight_preprocessed_final.csv")
    df["scheduled_datetime"] = pd.to_datetime(df["scheduled_datetime"])
    df = df.sort_values("scheduled_datetime").reset_index(drop=True)
    X = df[FEATURES].copy()
    X["airline_code"] = LabelEncoder().fit_transform(X["airline_code"].astype(str))
    split = int(len(df) * .8)
    with (ROOT / "03_modeling/best_flight_delay_model.pkl").open("rb") as f:
        model = pickle.load(f)
    if model.get_booster().feature_names != FEATURES:
        raise RuntimeError("피처 순서 불일치")
    y = df["delay_target"].iloc[split:]
    prob = model.predict_proba(X.iloc[split:])[:,1]
    print("Test:", len(y))
    print(classification_report(y, (prob >= .55).astype(int)))
    print("ROC-AUC:", roc_auc_score(y, prob))
if __name__ == "__main__":
    main()
