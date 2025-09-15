SHELL := /bin/sh

.PHONY: dev up down logs api web fmt lint test

dev: up logs

up:
	docker compose up --build -d

down:
	docker compose down -v

logs:
	docker compose logs -f api web

api:
	uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000

web:
	cd web && npm install && npm run dev

fmt:
	cd backend && ruff check . --fix && ruff format .

lint:
	cd backend && ruff check .

test:
	cd backend && pytest -q


