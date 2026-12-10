from pathlib import Path
line = "Your session expired — and so did the three hours you spent pretending you saved it."
assert len(line) <= 199, len(line)
outdir = Path(__file__).parent / "output"
outdir.mkdir(exist_ok=True)
(outdir / "entry.txt").write_text(line, encoding="utf-8")
print(line)
