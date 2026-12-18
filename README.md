# build-your-own-cs-hub

> **Aprender construindo (learn by building).** Este repositório é um hub prático de
> estudos e engenharia de software: cada tópico termina com uma **prova de construção**
> — código rodando, um diagrama, um benchmark ou um relatório — e não só com leitura passiva.

🇧🇷 Português · [English version](README.en.md)

## Como funciona

1. Escolha um tópico em [`topics/`](topics/).
2. Siga as etapas do README do tópico (estudar → construir → provar).
3. Entregue a **prova de construção** usando [`templates/prova-de-construcao.md`](templates/prova-de-construcao.md).
4. Marque o checklist, atualize a tabela abaixo e faça commit seguindo a convenção.

## Estrutura do repositório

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

## Tabela de progresso

| # | Tópico | Pasta | Prova de construção | Status |
|---|--------|-------|---------------------|--------|
| 1 | Lógica de programação com Python | `topics/01-logica-python` | Exercícios com pytest verdes + mini-projeto | 🟡 em andamento |
| 2 | Globalização e avanços tecnológicos | `topics/02-globalizacao-tecnologia` | Relatório de estudo de caso | ⚪ não iniciado |
| 3 | freeCodeCamp | `topics/03-freecodecamp` | Trilha concluída + 1 contribuição/PR | ⚪ não iniciado |
| 4 | APIs públicas | `topics/04-apis-publicas` | Cliente com mock + testes sem rede | 🟡 em andamento |
| 5 | Livros de programação gratuitos | `topics/05-livros-gratuitos` | Curadoria comentada + resumo aplicado | ⚪ não iniciado |
| 6 | Roadmaps de desenvolvimento | `topics/06-roadmaps` | Trilha escolhida com marcos de projeto | ⚪ não iniciado |
| 7 | System Design | `topics/07-system-design` | Diagrama + ADR do encurtador de URLs | ⚪ não iniciado |
| 8 | Entrevistas e base universitária | `topics/08-entrevistas-base-universitaria` | Simulado cronometrado + análise | ⚪ não iniciado |
| 9 | OpenClaw | `topics/09-openclaw` | Setup local documentado + experimento | ⚪ não iniciado |
| 10 | Build Your Own X | `topics/10-build-your-own` | 1 implementação do zero com testes | ⚪ não iniciado |
| 11 | Listas Awesome (sindresorhus/awesome) | `topics/11-awesome-lists` | Stack montada e justificada | ⚪ não iniciado |

Legenda: ⚪ não iniciado · 🟡 em andamento · 🟢 concluído (prova entregue)

## Como executar localmente

```bash
git clone https://github.com/IranVilacas/build-your-own-cs-hub.git
cd build-your-own-cs-hub

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r topics/01-logica-python/requirements-dev.txt

make test                        # ou: python3 -m pytest topics/01-logica-python/tests -q
```

## Convenção de commits

[Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/): `tipo(escopo): descrição curta`.

```text
feat(python): adiciona busca binária com testes
fix(apis): trata timeout no cliente mock
docs(system-design): ADR do encurtador de URLs
test(python): cobre palíndromo com acentos
chore(ci): roda pytest do tópico 4
```

Tipos usados: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`. Detalhes em [`docs/convencoes.md`](docs/convencoes.md).

## Como contribuir

Veja [`CONTRIBUTING.md`](CONTRIBUTING.md). Resumo: abra uma issue (bug, ideia ou prova de
construção), crie uma branch `feat/...` ou `docs/...`, garanta `make test` verde e abra o PR
preenchendo o template.

## Licença

[MIT](LICENSE) © 2026 Iran Vilacas.
