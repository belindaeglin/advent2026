lint:
	ruff format .
	ruff check . --fix
	mypy .

1:
	python day1.py

2:
	python day2.py