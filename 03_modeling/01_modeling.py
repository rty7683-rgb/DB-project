"""팀원 최신 2단계(1).ipynb의 코드 (경로 및 재학습 출력명만 조정).
발표는 코드 설명 위주. 재학습하지 않아도 되며 기존 모델은 덮어쓰지 않는다.
"""
from pathlib import Path
import sys
import pickle
import pandas as pd
import numpy as np
import sklearn
import xgboost as xgb
import lightgbm as lgb
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import TimeSeriesSplit, GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score, classification_report

HERE = Path(__file__).resolve().parent

def main():
    print(f"Python 버전: {sys.version.split()[0]}")
    print(f"pandas 버전: {pd.__version__}")
    print(f"numpy 버전: {np.__version__}")
    print(f"scikit-learn 버전: {sklearn.__version__}")
    print(f"xgboost 버전: {xgb.__version__}")
    print(f"lightgbm 버전: {lgb.__version__}")

    # 1. 데이터 로드 및 시간순 정렬
    df = pd.read_csv(HERE / 'flight_preprocessed_final.csv')
    df['scheduled_datetime'] = pd.to_datetime(df['scheduled_datetime'])
    df = df.sort_values('scheduled_datetime').reset_index(drop=True)
    y = df['delay_target']

    # 2. 피처 선정 및 범주형 데이터 인코딩
    feature_cols = [
        'airline_code', 'regular_type', 'hour', 'weekday', 'is_weekend', 'month',
        'departure_count_60m', 'temperature', 'humidity', 'rainfall', 'visibility',
        'pressure', 'wind_speed', 'wind_direction_sin', 'wind_direction_cos'
    ]
    X = df[feature_cols].copy()
    le = LabelEncoder()
    X['airline_code'] = le.fit_transform(X['airline_code'].astype(str))

    # 3. 시간순 학습 / 검증 데이터 분할
    split_idx = int(len(df) * 0.8)
    X_train, X_test = X.iloc[:split_idx].copy(), X.iloc[split_idx:].copy()
    y_train, y_test = y.iloc[:split_idx].copy(), y.iloc[split_idx:].copy()
    print(f"데이터 분할 완료 (시간순) -> Train: {len(X_train)}건, Test: {len(X_test)}건\n")

    # 4. 복수 모델 성능 비교
    models = {
        'RandomForest': RandomForestClassifier(random_state=42, n_jobs=-1),
        'XGBoost': XGBClassifier(random_state=42, eval_metric='logloss'),
        'LightGBM': LGBMClassifier(random_state=42, verbose=-1)
    }
    results = []
    for name, model in models.items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        probs = model.predict_proba(X_test)[:, 1]
        results.append({
            'Model': name,
            'Accuracy': accuracy_score(y_test, preds),
            'F1-Score': f1_score(y_test, preds),
            'ROC-AUC': roc_auc_score(y_test, probs)
        })
    print("[복수 모델 성능 비교]")
    print(pd.DataFrame(results).to_string(index=False))
    print()

    # 5. 클래스 불균형 보정 및 XGBoost 하이퍼파라미터 튜닝
    neg_count = (y_train == 0).sum()
    pos_count = (y_train == 1).sum()
    scale_weight = neg_count / pos_count
    tscv = TimeSeriesSplit(n_splits=3)
    param_grid = {
        'learning_rate': [0.05, 0.1],
        'max_depth': [4, 6],
        'n_estimators': [100, 200]
    }
    xgb_tuning = XGBClassifier(
        scale_pos_weight=scale_weight,
        random_state=42,
        eval_metric='logloss'
    )
    grid_search = GridSearchCV(
        estimator=xgb_tuning,
        param_grid=param_grid,
        scoring='f1',
        cv=tscv,
        n_jobs=-1
    )
    grid_search.fit(X_train, y_train)
    best_xgb = grid_search.best_estimator_
    print(f"최적 하이퍼파라미터: {grid_search.best_params_}\n")

    # 6. 고정 임계값 및 최종 평가
    y_probs = best_xgb.predict_proba(X_test)[:, 1]
    optimal_threshold = 0.55
    y_final_pred = (y_probs >= optimal_threshold).astype(int)
    print(f"[최적 XGBoost 모델 최종 성능 (Threshold = {optimal_threshold})]")
    print(classification_report(y_test, y_final_pred))

    # 7. 최적 모델 직렬화 저장 (기존 pkl 덮어쓰기 방지)
    model_filename = HERE / 'retrained_flight_delay_model.pkl'
    with open(model_filename, 'wb') as f:
        pickle.dump(best_xgb, f)
    print(f"저장 완료: {model_filename}")

if __name__ == '__main__':
    main()
