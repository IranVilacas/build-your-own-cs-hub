# 07 · Introdução ao projeto de sistemas (System Design)

## Objetivo
Pensar sistemas em escala com trade-offs explícitos: escalabilidade, cache, filas, sharding e diagramas que outra pessoa consegue criticar.

## O que estudar e construir (em etapas)
1. Fundamentos: latência x throughput, disponibilidade, consistência (CAP na prática).
2. Blocos: load balancer, cache (TTL, invalidação), filas/workers, banco relacional x NoSQL, sharding.
3. Estude o exemplo `exemplos/encurtador-urls.md` e redesenhe para 10x e 100x de tráfego.
4. Registre decisões em ADR (`template-adr.md`): contexto, decisão, consequências.

## Arquivos
- [`exemplos/encurtador-urls.md`](exemplos/encurtador-urls.md) — exemplo trabalhado.
- [`template-adr.md`](template-adr.md) — modelo de Architecture Decision Record.

## Tutoriais externos
- [EN] [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer)
- [PT-BR] [TODO: verificar URL] — fonte oficial em português ainda não confirmada
- [ES] [TODO: verificar URL] — fonte oficial em espanhol ainda não confirmada

> Links marcados por idioma. Onde não há fonte oficial/estável confirmada, fica `[TODO: verificar URL]` em vez de um link inventado.

## Prova de construção
Diagrama + ADR do encurtador de URLs (ou sistema à escolha) com estimativas de escala, trade-offs e gargalos nomeados.

## Checklist de progresso
- [ ] Etapa 1 concluída
- [ ] Etapa 2 concluída
- [ ] Etapa 3 concluída
- [ ] Prova de construção entregue (código, diagrama, benchmark ou relatório)
- [ ] Revisão escrita: o que aprendi, o que travou, próximo passo
