# 모델 담당 — 2단계 모델 비교·최적화·저장 (3분)

**01_modeling.py**: 팀원이 보내준 최신 2단계(1).ipynb의 학습 코드를 Python 파일로 옮겼다. 데이터 경로를 파일 기준으로 지정하고, 재학습 시 원래 pkl이 덮어써지지 않도록 출력 파일명을 변경했다. 원본 ipynb는 별도 전달 ZIP에 있다.

발표 순서:
1. flight_preprocessed_final.csv: 운항 + 기상 34,760건.
2. 입력변수 15개, 항공사 LabelEncoder, 시간순 80:20 분할(27,808 / 6,952).
3. RandomForest / XGBoost / LightGBM 비교. F1 기준 XGBoost 선정 (AUC는 LightGBM이 가장 높음).
4. scale_pos_weight 및 TimeSeriesSplit(3), GridSearchCV(8조합), 최적값 learning_rate=0.1, max_depth=4, n_estimators=100.
5. 임계값 0.55 고정, 평가 결과 및 pickle 저장 코드 설명.
6. 실제 저장된 best_flight_delay_model.pkl 파일 표시. 발표 중 재학습 불필요.

## 팀원 노트북에 저장된 결과 (재실행 검증 전)

| Model | Accuracy | F1 | AUC |
|---|---:|---:|---:|
| RandomForest | 0.864643 | 0.012592 | 0.540593 |
| XGBoost | 0.837745 | 0.056856 | 0.581825 |
| LightGBM | 0.859033 | 0.044834 | 0.613012 |

튜닝 및 임계값 0.55 적용 후 테스트 6952건(정상 6016/지연 936): accuracy 0.62, 지연 precision 0.18, recall 0.50, F1 0.26 (노트북 출력 반올림).
모델은 직전 개선 pkl과 동일한 SHA-256: 645127e0869388c3d254aa9702bc938b6bacdb826231dd2bbdabaf621ccac77a.
입력 CSV 후보 SHA-256: a4359f4aeee47cbe79856a940dbe356a8bd969d091121e454ccab86b2ce4d3c5 (실제 모델 예측 재현은 아직 확인 전).

Python 3.13.18, pandas 2.2.3, numpy 2.4.6, sklearn 1.6.1, xgboost 3.4.1, lightgbm 4.6.0 (팀원 보고). 별도 환경에 설치 가능한지 확인 필요.
주의: 원본 코드는 전체 데이터에 인코더 fit, 테스트 성능으로 모델 비교, 임계값 0.55 고정이다. 독립 검증에 의한 임계값 최적화라고 설명하지 않는다. 3단계는 학습 방식/순서를 재현하고 저장 모델을 사용한다.
