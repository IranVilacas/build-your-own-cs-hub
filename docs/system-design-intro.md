# 07 · Introdução ao projeto de sistemas (System Design)

> Material detalhado, exemplos e templates deste tópico: [`topics/07-system-design/`](../topics/07-system-design/README.md).


## Objetivo
Pensar sistemas em escala com trade-offs explícitos: escalabilidade, cache, filas, sharding e diagramas que outra pessoa consegue criticar.

## O que estudar e construir (em etapas)
1. Fundamentos: latência x throughput, disponibilidade, consistência (CAP na prática).
2. Blocos: load balancer, cache (TTL, invalidação), filas/workers, banco relacional x NoSQL, sharding.
3. Estude o exemplo `../topics/07-system-design/exemplos/encurtador-urls.md` e redesenhe para 10x e 100x de tráfego.
4. Registre decisões em ADR (`../topics/07-system-design/template-adr.md`): contexto, decisão, consequências.

## Arquivos
- [`../topics/07-system-design/exemplos/encurtador-urls.md`](../topics/07-system-design/exemplos/encurtador-urls.md) — exemplo trabalhado.
- [`../topics/07-system-design/template-adr.md`](../topics/07-system-design/template-adr.md) — modelo de Architecture Decision Record.

## Tutoriais externos
- [EN] [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer)
- [EN] [ByteByteGo Blog](https://blog.bytebytego.com/)
- [PT] [TODO: verificar URL estável]

> Links marcados por idioma. Onde não há fonte oficial/estável confirmada, fica `[TODO: verificar URL estável]` em vez de um link inventado.

## Prova de construção
Desenhar arquitetura com load balancer, cache, fila e banco particionado, documentando trade-offs.

## Checklist de progresso
- [ ] Etapa 1 concluída
- [ ] Etapa 2 concluída
- [ ] Etapa 3 concluída
- [ ] Prova de construção entregue (código, diagrama, benchmark ou relatório)
- [ ] Revisão escrita: o que aprendi, o que travou, próximo passo
