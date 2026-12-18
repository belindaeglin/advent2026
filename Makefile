lint:
	ruff format .
	ruff check . --fix
	mypy .

1:
	python day1.py

5:
	python day5.py