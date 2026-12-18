lint:
	ruff format .
	ruff check . --fix
	mypy .

1:
	python day1.py

4: 
	python day4.py