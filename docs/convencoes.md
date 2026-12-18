# Convenções do repositório

## Commits (Conventional Commits)
Formato: `tipo(escopo): descrição no imperativo, minúscula, sem ponto final`.

| Tipo | Uso |
|------|-----|
| `feat` | novo exercício, projeto ou funcionalidade |
| `fix` | correção de bug |
| `docs` | README, relatório, diagrama, ADR |
| `test` | testes novos ou corrigidos |
| `refactor` | reorganização sem mudar comportamento |
| `chore` | CI, Makefile, .gitignore, templates |

Escopos sugeridos: `python`, `globalizacao`, `freecodecamp`, `apis`, `livros`,
`roadmaps`, `system-design`, `entrevistas`, `openclaw`, `build-your-own`, `awesome`, `ci`.

## Branches
- `feat/<assunto>`, `fix/<assunto>`, `docs/<assunto>` — sempre a partir de `main`.

## Estrutura de cada tópico
- `README.md` com objetivo, etapas, tutoriais externos por idioma, prova de construção e checklist.
- Código em `src/` (ou `examples/`), testes em `tests/`, entregas em `provas/` quando fizer sentido.

## Links
Idioma marcado (`[PT-BR]`/`[EN]`/`[ES]`), fontes oficiais primeiro,
`[TODO: verificar URL]` quando não houver certeza — nunca URL inventada.
