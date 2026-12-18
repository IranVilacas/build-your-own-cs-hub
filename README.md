# Build Your Own CS Hub

<p align="center"><img src="assets/logo-peste-negra-nome.svg" alt="Peste Negra — marca dos projetos do Iran" width="720"></p>

Repositório prático de estudos em Ciência da Computação e Engenharia de Software guiado por **aprender construindo** (*learn by building*), em vez de leitura passiva.

> Regra do projeto: cada tópico exige pelo menos uma **prova de construção** (código, teste, diagrama, script ou experimento) e referências externas em múltiplos idiomas.

🇧🇷 Português · [English version](README.en.md)

## Progresso (Checklist)

- [ ] 01. Lógica de programação com Python (`src/logic_python/`)
- [ ] 02. Globalização e avanços tecnológicos (`docs/globalization-and-tech.md`)
- [ ] 03. Repositório freeCodeCamp (`roadmaps/freecodecamp-guide.md`)
- [ ] 04. APIs públicas (`roadmaps/public-apis.md`)
- [ ] 05. Livros de programação gratuitos (`roadmaps/free-books.md`)
- [ ] 06. Roteiro de desenvolvimento / Roadmaps (`README.md` + trilhas)
- [ ] 07. Introdução ao projeto de sistemas (`docs/system-design-intro.md`)
- [ ] 08. Entrevistas de programação na universidade (`roadmaps/university-interviews.md`)
- [ ] 09. OpenClaw (`docs/openclaw.md`)
- [ ] 10. Construir do zero: DB, compilador, SO, Docker, Git ou Blockchain (`build-your-own/`)
- [ ] 11. Repositório `sindresorhus/awesome` (`roadmaps/awesome-lists.md`)

## Provas de construção e referências

| # | Tópico | Prova de construção | Referências |
|---|--------|---------------------|-------------|
| 01 | Lógica com Python | Implementar funções puras e passar em `pytest -v` | [PT] [Tutorial oficial do Python](https://docs.python.org/pt-br/3/tutorial/) · [EN] [Real Python](https://realpython.com/) · [ES] [TODO: verificar URL estável] |
| 02 | Globalização e tecnologia | Resumo de 1 página comparando cadeias de suprimento de semicondutores, regulação e trabalho remoto | [EN] [MIT Technology Review](https://www.technologyreview.com/) · [PT] [TODO: verificar URL estável] · [ES] [El País — Tecnología](https://elpais.com/tecnologia/) |
| 03 | freeCodeCamp | Concluir um projeto certificável e abrir um rascunho de nota de estudo no repo | [EN] [freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) · [PT] [freeCodeCamp em português](https://www.freecodecamp.org/portuguese/) · [ES] [freeCodeCamp en español](https://www.freecodecamp.org/espanol/) |
| 04 | APIs públicas | Criar um cliente CLI com tratamento de rate limit, timeout e mock de respostas | [EN] [public-apis/public-apis](https://github.com/public-apis/public-apis) · [EN] [MDN — Introduction to web APIs](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs/Introduction) · [PT] [MDN em português](https://developer.mozilla.org/pt-BR/) |
| 05 | Livros gratuitos | Selecionar 3 livros (base, sistemas, arquitetura) e registrar 5 lições aplicáveis por obra | [EN] [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books) · [EN] [Teach Yourself CS](https://teachyourselfcs.com/) · [ES] [TODO: verificar URL estável] |
| 06 | Roadmaps | Montar um plano trimestral com 1 projeto integrador por mês | [EN] [roadmap.sh](https://roadmap.sh/) · [PT] [TODO: verificar URL estável] · [ES] [TODO: verificar URL estável] |
| 07 | System Design | Desenhar arquitetura com load balancer, cache, fila e banco particionado, documentando trade-offs | [EN] [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) · [EN] [ByteByteGo Blog](https://blog.bytebytego.com/) · [PT] [TODO: verificar URL estável] |
| 08 | Entrevistas na universidade | Resolver 15 problemas clássicos analisando complexidade de tempo e espaço | [EN] [MIT OpenCourseWare](https://ocw.mit.edu/) · [EN] [NeetCode Roadmap](https://neetcode.io/roadmap) · [PT] [TODO: verificar URL estável] |
| 09 | OpenClaw | Subir ambiente local, documentar permissões/segurança e automatizar um fluxo simples | [EN] [site oficial](https://openclaw.ai) · [EN] [documentação oficial](https://docs.openclaw.ai) · [EN] [openclaw/openclaw](https://github.com/openclaw/openclaw) · [PT] notas em `docs/openclaw.md` · [ES] [TODO: verificar URL estável] |
| 10 | Construir do zero | Escolher 1 componente por ciclo e entregar um MVP funcional com testes | [EN] [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) · [EN] [Crafting Interpreters](https://craftinginterpreters.com/) · [PT] [TODO: verificar URL estável] |
| 11 | Listas Awesome | Filtrar uma lista awesome-* e comparar 3 ferramentas por critérios de manutenção e licença | [EN] [sindresorhus/awesome](https://github.com/sindresorhus/awesome) · [PT] guia em `roadmaps/awesome-lists.md` · [ES] [TODO: verificar URL estável] |

> Links marcados por idioma. Onde não há fonte oficial/estável confirmada, fica
> `[TODO: verificar URL estável]` em vez de um link inventado.

## Estrutura do repositório

```
build-your-own-cs-hub/
├── LICENSE
├── Makefile
├── pyproject.toml
├── README.md
├── docs/
│   ├── globalization-and-tech.md
│   ├── openclaw.md
│   └── system-design-intro.md
├── roadmaps/
│   ├── awesome-lists.md
│   ├── free-books.md
│   ├── freecodecamp-guide.md
│   ├── public-apis.md
│   └── university-interviews.md
├── src/
│   └── logic_python/
│       ├── __init__.py
│       └── challenges.py
├── tests/
│   └── test_challenges.py
└── build-your-own/
    ├── database/
    ├── compiler/
    ├── os/
    ├── docker/
    ├── git/
    └── blockchain/
```

> Além da estrutura acima, `topics/` guarda o material detalhado de cada um dos
> 11 tópicos (etapas, exemplos, mini-projetos), `templates/` traz modelos de
> prova de construção/relatório/benchmark e `.github/` os templates de
> issues/PR e o CI.

## Como executar localmente

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install pytest
pytest -v
```

Ou, com tudo de uma vez (testes da raiz + tópico 1 + mock de APIs):

```bash
make test
```

## Convenção de commits

[Conventional Commits](https://www.conventionalcommits.org/), por exemplo:

- `feat(logic): add sliding window solver`
- `docs(system-design): add caching trade-offs`
- `test(logic): cover edge cases`

## Como contribuir

1. Escolha um tópico no checklist e leia o arquivo dele em `docs/`, `roadmaps/`
   ou `topics/`.
2. Construa a **prova de construção** do tópico (código, teste, diagrama,
   script ou experimento) usando os modelos em `templates/`.
3. Rode `pytest -v` (ou `make test`) e garanta que está verde.
4. Abra um PR com commit no padrão acima; detalhes em
   [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença

[MIT](LICENSE) © 2026 Iran Vilacas.
