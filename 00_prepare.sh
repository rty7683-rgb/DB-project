#!/usr/bin/env bash
# 기존 Codespace에 대한 발표 전 점검만 수행. 컨테이너/DB 삭제 및 데이터 수정 없음.
set -euo pipefail
cd "$(dirname "$0")"
echo "[1/4] Oracle 컨테이너 확인"
docker inspect oracle-free-lite >/dev/null
if [ "$(docker inspect -f '{{.State.Running}}' oracle-free-lite)" != "true" ]; then
    docker start oracle-free-lite
fi
for ((i=0; i<60; i++)); do
    state=$(docker inspect -f '{{if .State.Health}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}' oracle-free-lite)
    if [ "$state" = "healthy" ]; then break; fi
    sleep 2
done
if [ "$state" != "healthy" ]; then
    echo "Oracle 준비 실패: $state. docker logs --tail 50 oracle-free-lite 확인" >&2
    exit 1
fi
echo "[2/4] Python 환경과 필수 파일 확인"
test -x .venv/bin/python
test -x .venv-model/bin/python
for f in '01_database/data/flight_closing_all(1).csv' '01_database/data/weather_all(1).csv' '01_database/data/model_raw_from_oracle.csv' '03_modeling/flight_preprocessed_final.csv' '03_modeling/best_flight_delay_model.pkl' '03_modeling/02_modeling_original.ipynb'; do
    test -s "$f" || { echo "파일 누락: $f" >&2; exit 1; }
done
echo "[3/4] 모델·CSV 해시와 패키지 버전 확인"
.venv-model/bin/python - <<'PY'
from pathlib import Path
import hashlib, sys
import pandas, numpy, sklearn, xgboost, lightgbm, oracledb
expected = (("Python", ".".join(map(str,sys.version_info[:3])), "3.13.18"), ("pandas",pandas.__version__,"2.2.3"), ("numpy",numpy.__version__,"2.4.6"), ("sklearn",sklearn.__version__,"1.6.1"), ("xgboost",xgboost.__version__,"3.4.1"), ("lightgbm",lightgbm.__version__,"4.6.0"))
for name, actual, version in expected:
    print(name, actual)
    if actual != version:
        raise SystemExit(f"버전 불일치: {name} ({version} 필요)")
for name, expected in [("flight_preprocessed_final.csv","a4359f4aeee47cbe79856a940dbe356a8bd969d091121e454ccab86b2ce4d3c5"),("best_flight_delay_model.pkl","645127e0869388c3d254aa9702bc938b6bacdb826231dd2bbdabaf621ccac77a")]:
    actual = hashlib.sha256((Path("03_modeling") / name).read_bytes()).hexdigest()
    if actual != expected:
        raise SystemExit(f"파일 해시 불일치: {name}")
    print(name, "OK")
PY
echo "[4/4] 실제 Oracle 데이터 확인 (비밀번호 입력)"
.venv-model/bin/python - <<'PY'
import sys
sys.path.insert(0, "02_preprocessing")
from db_config import connect
with connect() as con, con.cursor() as cur:
    for name, expected in [("AIRLINE",109),("FLIGHT",34776),("FLIGHT_OPERATION",34776),("FLIGHT_WEATHER",34776),("WEATHER",5986),("TEST_DATA",6952)]:
        cur.execute(f"SELECT COUNT(*) FROM {name}")
        n = cur.fetchone()[0]
        print(name, n)
        if n != expected:
            raise SystemExit(f"데이터 건수 불일치: {name}")
    cur.execute("SELECT SUM(actual_label), COUNT(DISTINCT model_sha256), MIN(model_sha256), COUNT(DISTINCT csv_sha256), MIN(csv_sha256) FROM TEST_DATA")
    if cur.fetchone() != (936,1,"645127e0869388c3d254aa9702bc938b6bacdb826231dd2bbdabaf621ccac77a",1,"a4359f4aeee47cbe79856a940dbe356a8bd969d091121e454ccab86b2ce4d3c5"):
        raise SystemExit("TEST_DATA 검증 실패")
    cur.execute("SELECT COUNT(*) FROM MODEL_RESULT")
    print("MODEL_RESULT 누적 건수:",cur.fetchone()[0])
PY
echo "발표 준비 완료 — 00_START.md를 열고 Ctrl+Shift+V"
