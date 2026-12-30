SHELL := /usr/bin/env bash

.PHONY: help validate lint test up down clean

help:
	@echo "Available commands:"
	@echo "  make validate  - Validate YAML configs, Grafana provisioning, and dashboard JSON"
	@echo "  make lint      - Run Python syntax checks"
	@echo "  make test      - Execute automated test suite"
	@echo "  make up        - Start local Loki + Promtail + Grafana stack"
	@echo "  make down      - Stop local stack"
	@echo "  make clean     - Clean temporary Python cache files"

validate:
	python3 -c "import glob, json, yaml; yfiles = ['docker-compose.yml', 'loki-config.yaml', 'promtail-config.yaml', 'rules/loki-alerts.yaml', '.github/workflows/ci.yml'] + glob.glob('grafana/provisioning/**/*.yml', recursive=True) + glob.glob('k8s/*.yaml'); [list(yaml.safe_load_all(open(f))) for f in yfiles]; jfiles = glob.glob('grafana/provisioning/**/*.json', recursive=True); [json.load(open(f)) for f in jfiles]; print(f'Validated {len(yfiles)} YAML and {len(jfiles)} JSON files.')"

lint:
	python3 -m py_compile tests/test_validation.py

test:
	python3 -m pytest -v

up:
	docker compose up -d

down:
	docker compose down

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -exec rm -rf {} +
