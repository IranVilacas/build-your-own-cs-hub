# Como contribuir

Obrigado por querer construir junto! Regras simples:

## Fluxo
1. Abra uma issue usando um dos templates (bug, ideia/feature ou prova de construção).
2. Crie uma branch: `feat/<assunto>`, `fix/<assunto>` ou `docs/<assunto>`.
3. Faça mudanças pequenas e focadas; um tópico por PR, sempre que possível.
4. Rode `make test` e garanta que está verde.
5. Abra o PR preenchendo o template (o que foi construído, como testar, checklist).

## Commits
Conventional Commits, por exemplo:
- `feat(logic): add sliding window solver`
- `docs(system-design): add caching trade-offs`
- `test(logic): cover edge cases`
Veja `docs/convencoes.md`.

## Links externos
- Marque o idioma de cada link: `[PT-BR]`, `[EN]`, `[ES]`.
- Prefira fontes oficiais/estáveis (documentação do projeto, universidades, organizações).
- Nunca invente URL: sem certeza, escreva `[TODO: verificar URL]` sem link.

## Código
- Python: funções pequenas, type hints quando ajudar, testes com pytest ao lado do tópico.
- Nada de segredos no repositório: tokens e chaves vão em `.env` (ignorado pelo git),
  com um `.env.example` sem valores reais quando necessário.
