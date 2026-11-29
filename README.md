# 인천공항 국제선 여객 출발 지연 예측

## 발표 순서 (15분, PPT 없이 코드와 실제 DB 시연)

| 담당 | 폴더 | 시간 |
|---|---|---:|
| 팀원 A: 1단계 DB 설계·적재 | [01_database](01_database/) | 4분 |
| 팀원 B: 2단계 DB 접속·전처리 | [02_preprocessing](02_preprocessing/) | 3분 |
| 모델 담당: 2단계 모델 비교·최적화·저장 | [03_modeling](03_modeling/) | 3분 |
| 모델 담당 중심, 전원 숙지: 3단계 예측·저장 | [04_final_demo](04_final_demo/) | 4분 |
| 여유 | | 1분 |

각 폴더 README를 발표 순서대로 읽는다. 1·2단계는 코드 및 저장 데이터 설명, 3단계는 저장 모델 로딩부터 결과 INSERT/COMMIT까지 실제 실행하는 것이 목표다. 3단계 실행 코드는 추가 완료했으며 Oracle 적재 및 실제 예측 저장 테스트가 남아 있다.

## 발표 당일: 기존 Codespaces 브라우저 접속

1. GitHub 로그인 → https://github.com/codespaces → 기존 upgraded trout를 브라우저로 연다. 새 Codespace 생성, Delete, Rebuild는 하지 않는다.
2. 터미널에서 `docker ps -a`. oracle-free-lite가 멈춰 있으면 `docker start oracle-free-lite` 후 healthy 확인.
3. `cd /workspaces/DB-project` → `source .venv/bin/activate` → `python 02_preprocessing/01_connect.py`. 비밀번호는 입력 프롬프트 또는 환경변수로만 전달한다.
4. SQL Developer 왼쪽 AIRPORT 접속 → 기존 테이블 6개와 사전 준비한 TEST_DATA, SELECT 결과 확인.
5. 모델 시연용 .venv-model (Python 3.13.18) 설치 및 pkl 평가 재현 완료. 발표 전 04_final_demo/README.md의 TEST_DATA 준비와 리허설을 수행한다. 발표 중 .venv-model/bin/python 04_final_demo/02_predict_and_save.py 실행 후 SQL Developer에서 결과를 확인한다.

## 자료 및 안전

- 기존 DB와 원본 CSV는 Codespaces에 보존한다. 공개 GitHub에는 비밀번호, API 키, CSV, pkl을 올리지 않는다. 모델 담당자의 원본 노트북은 별도 로컬 전달 자료에 포함한다.
- 모델 입력 CSV: 03_modeling/flight_preprocessed_final.csv (수정된 혼잡도 데이터 34,760행). 모델: 03_modeling/best_flight_delay_model.pkl. 원본 노트북: 03_modeling/02_modeling_original.ipynb.
- 1단계 샘플 INSERT 및 DROP이 포함된 원본 SQL과 초기 전처리 코드는 backup-before-final-demo 브랜치에 보존했다. 실제 DB에서 실행하지 않는다.
- 복구·DB 추출·전처리 Python은 기존 자료를 기반으로 재작성한 시연용 코드다. 원래 PyCharm 최종 코드 원문과 동일하다고 설명하지 않는다.
- 2026-09-20~10-28 Oracle JOIN 추출 34,776행, 최종 전처리 34,760행. 기상정보 포함 수정 모델의 사용 허용 여부는 교수님 확인 필요.
- 학습 CSV의 혼잡도는 필터링된 과거 데이터 기준 예정 출발시간 ±30분의 레코드 수(자기 자신 포함)이다. 실제 실시간 혼잡도와 같다고 단정하지 않는다.
