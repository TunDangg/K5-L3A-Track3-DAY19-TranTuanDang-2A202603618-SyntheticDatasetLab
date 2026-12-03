PY    ?= python3
# Mặc định = cấu hình của dataset đã nộp (data/). Đổi MODEL/N/K thì dùng thư mục khác, đừng ghi nối vào data/.
MODEL ?= qwen2.5:3b
URL   ?= http://localhost:11434/v1
N     ?= 50
K     ?= 4
TEMP  ?= 0.8
EXTRA ?=
PILOT ?= pilot

RUN = $(PY) run.py --model $(MODEL) --base-url $(URL) --temperature $(TEMP) $(EXTRA)

.PHONY: all test redteam mock pilot run data clean-mock

## make all: test + red team + sinh dataset thật + lọc + thống kê
all: test redteam data

test:
	$(PY) tests.py

redteam:
	$(PY) redteam.py --out redteam_report.md

## make mock: test pipeline không cần model (số liệu KHÔNG dùng cho README)
mock:
	$(PY) run.py --backend mock --n-tasks 50 --k 6 --out data_mock/raw.jsonl
	$(PY) filter.py --raw data_mock/raw.jsonl --out-dir data_mock
	$(PY) stats.py --dir data_mock

## make pilot: 10 task × 4 lượt (seed 100000+, không trùng dataset chính) để đo pass rate
pilot:
	$(RUN) --n-tasks 10 --k 4 --seed-start 100000 --out $(PILOT)/raw.jsonl
	$(PY) filter.py --raw $(PILOT)/raw.jsonl --out-dir $(PILOT)
	$(PY) stats.py --dir $(PILOT)

## make data: chạy lớn N task × K lượt
data:
	$(RUN) --n-tasks $(N) --k $(K) --seed-start 0 --out data/raw.jsonl
	$(PY) filter.py --raw data/raw.jsonl --out-dir data
	$(PY) stats.py --dir data

clean-mock:
	rm -rf data_mock
