"""Build only the adjacent classroom C++ source and observe four local runs."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

SOURCE = Path(__file__).resolve().with_name("training_viewer.cpp")
TEXT = b"TRAINING_CASE_42 REVIEW_FIXTURE\n"
SCENARIOS = (
    ("A", "--about", TEXT),
    ("B", "--training-review", TEXT),
    ("C", "--training-review", None),
    ("D", "--training-review", b"demo\n"),
)


def build(folder):
    windows = os.name == "nt"
    exe = folder / ("TrainingViewer.exe" if windows else "TrainingViewer")
    if windows:
        compiler = shutil.which("cl.exe")
        if not compiler:
            raise RuntimeError("Use the x64 Native Tools Command Prompt for Visual Studio.")
        opts = ["/nologo", "/std:c++17", "/EHsc", "/W4", "/O2", "/Fe:TrainingViewer.exe"]
    else:
        compiler = shutil.which("g++") or shutil.which("clang++")
        if not compiler:
            raise RuntimeError("Expected g++ or clang++ on PATH.")
        opts = ["-std=c++17", "-Wall", "-Wextra", "-O2", "-o", exe.name]
    # Keep object files and the executable inside this run's own directory.
    subprocess.run([compiler, *opts, str(SOURCE)], cwd=folder, timeout=90, check=True,
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return exe, Path(compiler).name


def measure():
    with TemporaryDirectory(prefix="viewer-study-") as tmp:
        root = Path(tmp).resolve()
        exe, compiler = build(root)
        binary = exe.read_bytes()
        rows = []
        for case, mode, content in SCENARIOS:
            work = root / case
            work.mkdir()
            lesson = work / "lesson.txt"
            if content is not None:
                lesson.write_bytes(content)
            result = subprocess.run([str(exe), mode], cwd=work, capture_output=True,
                                    timeout=10, text=True)
            after = lesson.read_bytes() if lesson.exists() else None
            rows.append({"case": case, "mode": mode,
                         "input_bytes": len(content) if content is not None else None,
                         "exit": result.returncode, "stdout": result.stdout.strip(),
                         "same_input_after_run": after == content})
        return {"compiler": compiler, "file": exe.name, "size": len(binary),
                "sha256": hashlib.sha256(binary).hexdigest(),
                "marker_in_file": b"TRAINING_CASE_42" in binary,
                "same_binary_after_runs": exe.read_bytes() == binary, "observations": rows}


if __name__ == "__main__":
    try:
        print(json.dumps(measure(), indent=2))
    except subprocess.CalledProcessError as exc:
        raise SystemExit(exc.stdout.decode(errors="replace")) from exc
    except (RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
        raise SystemExit(str(exc)) from exc
