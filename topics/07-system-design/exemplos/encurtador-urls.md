# Exemplo · Encurtador de URLs (System Design)

## Requisitos
- Criar código curto para uma URL longa; redirecionar (301/302) ao acessar.
- Leitura >> escrita (ex.: 100:1). Links podem expirar. Analytics básico de cliques (opcional).

## Estimativa rápida (ordem de grandeza)
- 10 milhões de URLs novas/mês ≈ 4 escritas/s; leituras ≈ 400/s. Cabe num servidor —
  o exercício é desenhar para crescer: 100x ⇒ 40 mil leituras/s pedem cache + réplicas.

## Desenho
```
cliente → load balancer → API (stateless) → cache (código → URL)
                                        ↘ banco (código, URL, dono, expiração)
cliques → fila → worker de analytics (assíncrono, fora do caminho crítico)
```

## Decisões e trade-offs
- **Código**: contador em base62 (curto, sequencial/previsível) x hash truncado
  (colisões possíveis, precisa tratar). Comece com contador + embaralhamento se previsibilidade importar.
- **Cache**: leitura é o caminho quente; TTL curto + invalidação ao apagar/editar o link.
- **301 x 302**: 301 é cacheável pelo navegador (menos carga, menos analytics);
  302 preserva medição de cliques.
- **Sharding**: por hash do código quando um banco só não aguenta escrita/leitura;
  custo: consultas entre shards e rebalanceamento.

## Gargalos e próximos passos
- Ponto único de falha no banco → réplicas de leitura; escrita continua centralizada.
- Abuso/spam → rate limit por IP/conta e lista de domínios bloqueados.
