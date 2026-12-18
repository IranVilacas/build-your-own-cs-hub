# 04 · APIs públicas

## Objetivo
Consumir APIs públicas com maturidade: catálogo curado, autenticação, rate limits, retry/backoff e testes com mock — sem depender de rede para validar o código.

## O que estudar e construir (em etapas)
1. Catálogo: explore `catalogo.md` e escolha 2 APIs (1 sem auth, 1 com chave).
2. Autenticação: chave em `.env` (nunca no código), header vs. query string, rotação de chave.
3. Rate limits: leia os headers de limite, implemente backoff exponencial e cache simples.
4. Mocks: rode o exemplo `examples/cliente_mock.py` e os testes sem rede (`make test` na raiz).
5. Projeto: cliente real para 1 API escolhida, com testes mockados e README de uso.

## Exemplo incluído
- `examples/cliente_mock.py` — cliente HTTP só com stdlib (`urllib`), transporte injetável.
- `tests/test_cliente_mock.py` — pytest com transporte falso: nenhum acesso à rede.

## Tutoriais externos
- [EN] [public-apis/public-apis — catálogo curado](https://github.com/public-apis/public-apis)
- [PT-BR] [MDN — Fetch API](https://developer.mozilla.org/pt-BR/docs/Web/API/Fetch_API)
- [EN] [MDN — Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
- [ES] [MDN — Fetch API](https://developer.mozilla.org/es/docs/Web/API/Fetch_API)

> Links marcados por idioma. Onde não há fonte oficial/estável confirmada, fica `[TODO: verificar URL]` em vez de um link inventado.

## Prova de construção
Cliente de API com **testes mockados passando sem rede** (como o exemplo desta pasta) + nota curta sobre auth e rate limit da API escolhida.

## Checklist de progresso
- [ ] Etapa 1 concluída
- [ ] Etapa 2 concluída
- [ ] Etapa 3 concluída
- [ ] Prova de construção entregue (código, diagrama, benchmark ou relatório)
- [ ] Revisão escrita: o que aprendi, o que travou, próximo passo
