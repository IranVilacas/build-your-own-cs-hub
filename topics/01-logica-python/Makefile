.PHONY: test clean
test:
	python3 -m pytest tests mini-projetos/gerenciador-tarefas/tests -q
clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	rm -rf .pytest_cache
