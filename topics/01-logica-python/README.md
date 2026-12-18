# 01 · Lógica de programação com Python

## Objetivo
Dominar lógica de programação construindo: exercícios progressivos com testes automatizados (pytest) e mini-projetos, em vez de só assistir aulas.

## O que estudar e construir (em etapas)
1. Variáveis, condicionais e laços: reimplemente `fizzbuzz` e `contar_vogais` sem olhar a solução.
2. Strings e listas: palíndromo (ignorando acentos/caixa) e `two_sum` com dicionário (O(n)).
3. Recursão x iteração: Fibonacci iterativo e comparação de complexidade.
4. Busca e ordenação básicas: busca binária com testes de borda (lista vazia, alvo ausente).
5. Mini-projeto: gerenciador de tarefas em memória (`mini-projetos/gerenciador-tarefas/`) com CRUD e testes próprios.

## Estrutura
```
01-logica-python/
├── src/logica.py                  # funções dos exercícios
├── tests/test_logica.py           # pytest
├── mini-projetos/gerenciador-tarefas/
├── requirements-dev.txt
└── Makefile                       # make test
```

## Como rodar
```bash
pip install -r requirements-dev.txt
make test        # ou: python3 -m pytest tests -q
```

## Tutoriais externos
- [PT-BR] [Tutorial oficial de Python](https://docs.python.org/pt-br/3/tutorial/)
- [EN] [Python Tutorial (official)](https://docs.python.org/3/tutorial/)
- [ES] [Tutorial de Python](https://docs.python.org/es/3/tutorial/)
- [EN] [pytest documentation](https://docs.pytest.org/)
- [PT-BR] [Pro Git — para versionar os exercícios](https://git-scm.com/book/pt-br/v2)

> Links marcados por idioma. Onde não há fonte oficial/estável confirmada, fica `[TODO: verificar URL]` em vez de um link inventado.

## Prova de construção
Todos os testes verdes (`make test` na raiz ou `make test` nesta pasta) **e** o mini-projeto de tarefas funcionando com pelo menos 3 testes próprios. Entregue usando `templates/prova-de-construcao.md`.

## Checklist de progresso
- [ ] Etapa 1 concluída
- [ ] Etapa 2 concluída
- [ ] Etapa 3 concluída
- [ ] Prova de construção entregue (código, diagrama, benchmark ou relatório)
- [ ] Revisão escrita: o que aprendi, o que travou, próximo passo
