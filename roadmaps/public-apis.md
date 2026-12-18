# 04 · APIs públicas

> Material detalhado, exemplos e templates deste tópico: [`topics/04-apis-publicas/`](../topics/04-apis-publicas/README.md).


## Objetivo
Consumir APIs públicas com maturidade: catálogo curado, autenticação, rate limits, retry/backoff e testes com mock — sem depender de rede para validar o código.

## O que estudar e construir (em etapas)
1. Catálogo: explore `../topics/04-apis-publicas/catalogo.md` e escolha 2 APIs (1 sem auth, 1 com chave).
2. Autenticação: chave em `.env` (nunca no código), header vs. query string, rotação de chave.
3. Rate limits: leia os headers de limite, implemente backoff exponencial e cache simples.
4. Mocks: rode o exemplo `../topics/04-apis-publicas/examples/cliente_mock.py` e os testes sem rede (`make test` na raiz).
5. Projeto: cliente real para 1 API escolhida, com testes mockados e README de uso.

## Exemplo incluído
- `../topics/04-apis-publicas/examples/cliente_mock.py` — cliente HTTP só com stdlib (`urllib`), transporte injetável.
- `../topics/04-apis-publicas/tests/test_cliente_mock.py` — pytest com transporte falso: nenhum acesso à rede.

## Tutoriais externos
- [EN] [public-apis/public-apis](https://github.com/public-apis/public-apis)
- [EN] [MDN — Introduction to web APIs](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs/Introduction)
- [PT] [MDN em português](https://developer.mozilla.org/pt-BR/)

> Links marcados por idioma. Onde não há fonte oficial/estável confirmada, fica `[TODO: verificar URL estável]` em vez de um link inventado.

## Prova de construção
Criar um cliente CLI com tratamento de rate limit, timeout e mock de respostas.

## Checklist de progresso
- [ ] Etapa 1 concluída
- [ ] Etapa 2 concluída
- [ ] Etapa 3 concluída
- [ ] Prova de construção entregue (código, diagrama, benchmark ou relatório)
- [ ] Revisão escrita: o que aprendi, o que travou, próximo passo
