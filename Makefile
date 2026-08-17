# The schedule, documented. `make run` is the single entry point; the cron
# line below is how a machine would run it nightly at 06:00 - copy it into
# `crontab -e` when your track's checkpoint asks for it. (On Windows, Task
# Scheduler pointing at `python pipeline.py` plays the same role.)
#
#   0 6 * * * cd /path/to/start-dataeng-python-duckdb && python pipeline.py

run:
	python pipeline.py
