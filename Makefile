.PHONY: help test test-python test-apis clean

help:
	@echo "make test         - roda todos os testes (topico 1 + mock de APIs)"
	@echo "make test-python  - pytest do topico 1 (logica com Python)"
	@echo "make test-apis    - pytest do mock de APIs (topico 4, sem rede)"
	@echo "make clean        - remove caches (__pycache__, .pytest_cache)"

test: test-python test-apis

test-python:
	python3 -m pytest topics/01-logica-python/tests -q

test-apis:
	python3 -m pytest topics/04-apis-publicas/tests -q

clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	rm -rf .pytest_cache
