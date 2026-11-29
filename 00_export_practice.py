"""현재 Codespaces의 검증된 프로젝트를 팀원 연습용 ZIP으로 묶는다.
공개 GitHub에는 데이터/모델을 업로드하지 않는다. 로컬 ZIP만 만든다.
"""
from pathlib import Path
import subprocess
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "DB-project-practice.zip"
DATA = [
    "01_database/data/model_raw_from_oracle.csv",
    "01_database/data/flight_project_all(1).csv",
    "01_database/data/weather_all(1).csv",
    "01_database/data/flight_closing_all(1).csv",
    "01_database/data/arrival_detail_all(1).csv",
    "03_modeling/flight_preprocessed_final.csv",
    "03_modeling/best_flight_delay_model.pkl",
    "03_modeling/02_modeling_original.ipynb",
]
ROOT_FILES = {"00_START.md","00_PRACTICE.md","README.md","requirements.txt","requirements-modeling.txt"}
PREFIXES = ("01_database/", "02_preprocessing/", "03_modeling/", "04_final_demo/")
def main():
    # 수정된 tracked 파일이 있을 때는 자격증명 등 의도치 않은 변경 포함을 방지한다.
    status = subprocess.check_output(["git","status","--porcelain","--untracked-files=no"], cwd=ROOT, text=True)
    if status.strip():
        raise SystemExit("추적 중인 파일에 로컬 변경이 있습니다. 먼저 확인하세요. ZIP 미생성.")
    tracked = subprocess.check_output(["git","ls-files","-z"],cwd=ROOT).decode().split("\0")
    files = sorted(set(DATA + [p for p in tracked if p in ROOT_FILES or (p.startswith(PREFIXES) and Path(p).suffix in {".py",".sql",".md"})]))
    missing = [p for p in files if not (ROOT/p).is_file()]
    if missing:
        raise SystemExit("필수 파일 누락: " + ", ".join(missing))
    with ZipFile(OUT,"w",compression=ZIP_DEFLATED,compresslevel=6) as z:
        for p in files:
            z.write(ROOT/p,arcname="DB-project/"+p)
    with ZipFile(OUT) as z:
        if z.testzip() is not None:
            raise RuntimeError("ZIP CRC 검증 실패")
    print("연습용 ZIP 생성:", OUT.name)
    print("파일:", len(files), "크기:", round(OUT.stat().st_size/1024/1024,2),"MB")
    print("탐색기에서 ZIP 우클릭 → Download. 팀원에게만 전달.")
if __name__ == "__main__":
    main()
