.PHONY: dev test lint build down install

install:
	pip install -r backend/requirements.txt

dev:
	uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest backend/tests/ -v --cov=backend/app --cov-report=term-missing

lint:
	ruff check backend/
	ruff format --check backend/
	mypy backend/app/

build:
	docker-compose build

down:
	docker-compose down -v
