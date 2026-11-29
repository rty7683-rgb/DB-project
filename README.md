# 인천공항 국제선 여객 출발 지연 예측

**[발표 시작 페이지 (00_START.md)](00_START.md)** — 담당별 코드·데이터 링크와 실행 순서를 한 곳에 정리했습니다.

## 발표 및 연습

- [① DB 설계 및 적재 (4분)](01_database/README.md)
- [② DB 연동 및 전처리 (3분)](02_preprocessing/README.md)
- [③ 모델링 (3분)](03_modeling/README.md)
- [④ 3단계 실제 예측 및 DB 저장 (4분)](04_final_demo/README.md)
- [팀원 개인 연습 안내](00_PRACTICE.md)

발표는 기존 Codespaces에서 브라우저로 진행합니다. 준비 명령: `bash 00_prepare.sh`. 이후 00_START.md를 열고 Ctrl+Shift+V. 팀원 ZIP 제작: `python 00_export_practice.py`. 데이터·모델·원본 노트북은 공개 GitHub에 저장하지 않으므로 링크는 해당 파일이 있는 Codespaces 또는 팀원 ZIP에서 열어야 합니다.

## 검증 상태 및 주의

2026-11-29 기존 Codespaces에서 학습 CSV 34,760건, 테스트 6,952건, 저장 모델 평가 재현, DB 개별 조회/예측/INSERT/COMMIT, SQL Developer 조회를 확인했습니다. 첫 전체 실행은 29.61초, ROC-AUC 0.60134입니다. 기존 6개 테이블에 TEST_DATA를 추가했습니다. 새 준비·포장 스크립트와 최신 실행 확인 SQL은 별도 실행 확인이 필요합니다.

- 기존 upgraded trout Codespaces를 열고 Delete/Rebuild 하지 않습니다.
- DB 비밀번호·API 키·CSV·pkl은 Git에 올리지 않습니다.
- 원래 SQL과 이전 전처리는 backup-before-final-demo 브랜치에 보존됩니다. 복원/추출/전처리 코드는 재작성한 시연 코드이며 최초 원본과 동일하다고 주장하지 않습니다.
- 기상 포함 수정 모델의 사용 허용 여부는 교수님 확인 필요. 혼잡도는 과거 필터링 운항 레코드 수이며 실제 실시간 운항 혼잡도와 동일하지 않습니다.
