# build-your-own-cs-hub

<p align="center"><img src="assets/logo-peste-negra-nome.svg" alt="Peste Negra — Iran's project brand" width="720"></p>

> **Learn by building.** A practical hub for studying computer science and software
> engineering: every topic ends with a **proof of building** — running code, a diagram,
> a benchmark, or a report — not just passive reading.

[Versão em português](README.md) · 🇬🇧 English

## How it works

1. Pick a topic under [`topics/`](topics/).
2. Follow its README steps (study → build → prove).
3. Deliver the **proof of building** using [`templates/prova-de-construcao.md`](templates/prova-de-construcao.md).
4. Tick the checklist, update the table below, and commit following the convention.

## Repository structure

```
build-your-own-cs-hub/
├── README.md                  # este arquivo (PT-BR)
├── README.en.md               # English version
├── LICENSE                    # MIT
├── CONTRIBUTING.md
├── Makefile                   # make test / make clean
├── .gitignore
├── .github/
│   ├── ISSUE_TEMPLATE/        # bug, feature, prova de construção
│   ├── pull_request_template.md
│   └── workflows/ci.yml       # pytest no CI
├── docs/
│   └── convencoes.md          # commits, branches, estilo
├── templates/
│   ├── prova-de-construcao.md
│   ├── relatorio.md
│   └── benchmark.md
└── topics/
    ├── 01-logica-python/      # exercícios + pytest + mini-projeto
    ├── 02-globalizacao-tecnologia/
    ├── 03-freecodecamp/
    ├── 04-apis-publicas/      # catálogo + cliente com mock (sem rede)
    ├── 05-livros-gratuitos/
    ├── 06-roadmaps/           # backend, frontend, DevOps, segurança
    ├── 07-system-design/      # + exemplo: encurtador de URLs, ADR
    ├── 08-entrevistas-base-universitaria/
    ├── 09-openclaw/
    ├── 10-build-your-own/     # git, db, compiler, os, docker, blockchain
    └── 11-awesome-lists/
```

## Progress table

| # | Topic | Folder | Proof of building | Status |
|---|-------|--------|-------------------|--------|
| 1 | Programming logic with Python | `topics/01-logica-python` | Exercises with green pytest + mini-project | 🟡 in progress |
| 2 | Globalization & tech advances | `topics/02-globalizacao-tecnologia` | Case-study report | ⚪ not started |
| 3 | freeCodeCamp | `topics/03-freecodecamp` | Track finished + 1 contribution/PR | ⚪ not started |
| 4 | Public APIs | `topics/04-apis-publicas` | Mocked client + offline tests | 🟡 in progress |
| 5 | Free programming books | `topics/05-livros-gratuitos` | Annotated curation + applied summary | ⚪ not started |
| 6 | Development roadmaps | `topics/06-roadmaps` | Chosen track with project milestones | ⚪ not started |
| 7 | System Design | `topics/07-system-design` | Diagram + ADR for the URL shortener | ⚪ not started |
| 8 | Interviews & university foundations | `topics/08-entrevistas-base-universitaria` | Timed mock + analysis | ⚪ not started |
| 9 | OpenClaw | `topics/09-openclaw` | Documented local setup + experiment | ⚪ not started |
| 10 | Build Your Own X | `topics/10-build-your-own` | 1 from-scratch implementation with tests | ⚪ not started |
| 11 | Awesome lists (sindresorhus/awesome) | `topics/11-awesome-lists` | Assembled, justified stack | ⚪ not started |

## Running locally

```bash
git clone https://github.com/IranVilacas/build-your-own-cs-hub.git
cd build-your-own-cs-hub

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r topics/01-logica-python/requirements-dev.txt

make test                        # or: python3 -m pytest topics/01-logica-python/tests -q
```

## Commit convention

[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/): `type(scope): short description`.

```text
feat(python): add binary search with tests
fix(apis): handle timeout in the mock client
docs(system-design): ADR for the URL shortener
test(python): cover accented palindromes
chore(ci): run topic 4 pytest
```

Types used: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`. See [`docs/convencoes.md`](docs/convencoes.md).

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md): open an issue, branch as `feat/...` or `docs/...`,
keep `make test` green, and fill in the PR template.

## License

[MIT](LICENSE) © 2026 Iran Vilacas.
