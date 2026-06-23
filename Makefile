.PHONY: install lint test coverage run docker-build docker-run docker-stop

install:
	pip install -r requirements.txt

lint:
	flake8 src tests

test:
	pytest tests/ -v

coverage:
	pytest tests/ -v --cov=src --cov-report=term-missing --cov-report=xml

run:
	uvicorn src.main:app --reload

docker-build:
	docker build -t sentiment-ai:latest .

docker-run:
	docker run -d --name sentiment -p 8080:8000 sentiment-ai:latest

docker-stop:
	docker stop sentiment && docker rm sentiment
