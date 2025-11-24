install:
	uv sync

build:
	docker compose build

run:
	docker compose up -d

stop:
	docker compose down -t 0

test-integration:
	PYTHONPATH='./' uv run pytest tests/integration 