# ③ 모델 비교·최적화·저장 담당 — 3분

[← 발표 시작](../00_START.md)

| 시간 | 클릭하여 열기 | 설명할 내용 |
|---|---|---|
| 0:00~0:45 | [01_modeling.py](01_modeling.py) | 15개 입력변수, 항공사 LabelEncoder, 시간순 80:20 분할(27,808 / 6,952). |
| 0:45~1:25 | 같은 Python 파일의 models / results 부분 | Random Forest, XGBoost, LightGBM의 F1 및 AUC 비교. |
| 1:25~2:15 | 같은 파일의 param_grid / GridSearchCV 부분 | 클래스 불균형 보정, TimeSeriesSplit(3), 8개 조합, F1 기준 최적 파라미터. |
| 2:15~3:00 | [원본 노트북 및 저장된 출력](02_modeling_original.ipynb), 탐색기 pkl | 임계값 0.55, 결과 평가, pickle.dump 및 실제 저장 모델 파일 확인. |

### 설명 예시

“정상 항공편이 대부분이므로 정확도뿐 아니라 지연 탐지 F1을 비교했습니다. 세 모델 중 기본 XGBoost의 F1이 가장 높아 해당 모델을 튜닝했습니다. 시간순 교차검증과 GridSearchCV로 학습률 0.1, 깊이 4, 트리 100개를 선정했습니다. 클래스 불균형을 보정하고 임계값 0.55를 적용한 저장 모델은 테스트 6,952건에서 지연 재현율 약 50%, F1 약 0.26을 보였습니다. 해당 모델을 파일로 저장했습니다.”

**찾을 코드**: Ctrl+F → `feature_cols`, `split_idx`, `models =`, `scale_weight`, `param_grid`, `GridSearchCV(`, `optimal_threshold`, `pickle.dump`.

| Model (튜닝 전) | Accuracy | F1 | AUC |
|---|---:|---:|---:|
| RandomForest | 0.864643 | 0.012592 | 0.540593 |
| XGBoost | 0.837745 | 0.056856 | 0.581825 |
| LightGBM | 0.859033 | 0.044834 | 0.613012 |

최종 모델: Accuracy 0.62 / 지연 Precision 0.18 / Recall 0.50 / F1 0.26 / ROC-AUC 0.601342289507183. Codespaces에서 저장 pkl 로딩 및 전체 테스트 개별 예측 결과를 재현했습니다. 위 튜닝 전 비교 표는 팀원 노트북 기록입니다.

[최종 학습 CSV](flight_preprocessed_final.csv) / 원본 모델 best_flight_delay_model.pkl (탐색기에서 표시, 바이너리를 열 필요 없음). 학습 Python 코드는 원본 노트북에서 옮긴 것으로 경로와 재학습 출력명을 바꿨습니다. 실제 pkl은 팀원이 저장한 파일입니다.

주의: 학습 당시 전체 CSV에 인코더를 fit했고 테스트 성능으로 모델을 비교했습니다. 임계값은 0.55 고정이며 독립 검증으로 최적화했다고 설명하지 않습니다. 기상 변수를 포함한 수정 모델 사용 허용 여부는 교수님 확인 필요. 재학습 금지(발표에서는 저장 모델 사용).

[다음: ④ 실제 시연](../04_final_demo/README.md)
