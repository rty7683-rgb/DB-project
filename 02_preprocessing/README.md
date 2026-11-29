# ② DB 연동 및 전처리 담당 — 3분

[← 발표 시작](../00_START.md)

| 시간 | 클릭하여 열기 | 설명할 내용 |
|---|---|---|
| 0:00~0:35 | [db_config.py](db_config.py), [01_connect.py](01_connect.py) | oracledb를 이용한 Oracle 접속. 비밀번호는 코드에 저장하지 않는다. |
| 0:35~1:15 | [02_export_from_oracle.py](02_export_from_oracle.py), [DB 추출 CSV](../01_database/data/model_raw_from_oracle.csv) | 4개 테이블 JOIN, 국제선 여객 출발편 필터, fetchall → pandas DataFrame. |
| 1:15~2:35 | [03_preprocess.py](03_preprocess.py) | 정상/지연 라벨, 기상 매핑 시간 검증, 결측치 제거, 혼잡도, 시간 및 풍향 파생변수. |
| 2:35~3:00 | [최종 전처리 CSV](../03_modeling/flight_preprocessed_final.csv) | 34,760행, 19컬럼, 모델 피처 15개, 실제 라벨 0/1. |

### 설명 예시

“Python으로 Oracle에 접속한 뒤 항공편, 운항 상태, 운항별 기상 매핑, 기상정보를 JOIN해 DataFrame으로 추출했습니다. 예정 출발 1시간 전을 예측 기준으로 삼고 그 시점 이전 60분 이내의 기상 관측을 사용합니다. 정상·지연 라벨과 결측치를 정리하고 예정 출발시간 기준 ±30분 운항 레코드 수, 시간대·요일·주말·월, 풍향 sin/cos를 생성했습니다. 최종 학습 데이터는 34,760건이며 식별자와 라벨 등을 제외한 15개 변수를 모델에 사용했습니다.”

**찾을 코드**: Ctrl+F → `oracledb.connect`, `JOIN FLIGHT_OPERATION`, `pd.DataFrame`, `age =`, `np.searchsorted`, `wind_direction_sin`.

필요 시 발표 전에 실행 (발표 중 필수 아님):
```bash
.venv/bin/python 02_preprocessing/02_export_from_oracle.py
.venv/bin/python 02_preprocessing/03_preprocess.py
```

출력은 output/flight_preprocessed_demo.csv이며 학습 원본은 덮어쓰지 않습니다. 이 코드는 기존 자료를 기반으로 재작성한 시연 코드입니다. 확보한 Oracle 추출본에서 학습 CSV와 flight_id 기준 대조가 이루어졌지만, 수정 코드의 Codespaces 재실행 확인은 별도로 필요합니다. 혼잡도는 필터링된 과거 운항 레코드 수로 실제 운영 혼잡도와 동일하다고 단정하지 않습니다.

[다음: ③ 모델링](../03_modeling/README.md)
