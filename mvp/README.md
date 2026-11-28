# Restaura+ · MVP enxuto para a banca

Simulador para o pequeno produtor de Mato Grosso que quer recuperar uma área degradada. Ele responde:
**“Quanto preciso investir para recuperar esta área, quais receitas produtivas posso estimar, quanto falta financiar e qual é o próximo passo?”**

Percurso em 5 etapas: **1 · Minha área → 2 · Plano de recuperação → 3 · Custos e receitas → 4 · Como financiar → 5 · Resumo e próximos passos**.
É uma estimativa preliminar: não promete rentabilidade, financiamento, regularização ambiental nem créditos de carbono.

Prompts de origem: [MVP enxuto](../prompts/mvp/mvp-enxuto-simulador.md) e [plataforma completa](../prompts/mvp/plataforma-restauracao-carbono-mvp.md).
A plataforma completa (certificação, mercado de carbono, inventários, mapas e alertas) continua no código, fora da navegação principal:
o administrador acessa pelo bloco **Módulos técnicos (fora do MVP)**. O MVP v1 em React está em [_antigo/](_antigo/).

## Como rodar (Windows, macOS ou Linux)

Requisito: Python 3.11 ou superior. Não precisa de banco instalado: o padrão é SQLite.

```bash
cd mvp
python -m venv .venv
# Windows:  .venv\Scripts\activate     |  macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py carregar_demo      # apaga o banco e carrega os dados de DEMONSTRAÇÃO
python manage.py runserver
```

Abra http://127.0.0.1:8000. A tela de login tem atalhos para as contas de demonstração.

| Usuário | Perfil | Quem é (fictício) |
|---|---|---|
| `admin` | Administrador | Ana Ribeiro, coordenação da plataforma (também acessa `/admin/`) |
| `investidor` | Investidor / Instituição | Carla Menezes, Fundação Vereda Viva |
| `investidor2` | Investidor / Instituição | Paulo Henrique Lacerda, Cooperativa de Crédito Raiz Forte |
| `agricultor` | Agricultor | José Aparecido Moraes, Sítio Vereda Nova (Chapada dos Guimarães) |
| `agricultor2` | Agricultor | Maria das Dores Silva, Fazenda Capão Alto (Poconé) |
| `tecnico` | Técnico ambiental | Marina Kato (4 propriedades) |
| `tecnico2` | Técnico ambiental | Rafael Duarte (Sinop e Alta Floresta) |

Senha de todos: `restaura2026`.

Testes: `python manage.py test apps`, com 68 testes: 28 do simulador (validações, cálculo, fontes, empréstimo e percurso completo) e 40 da plataforma (permissões, regras e PDFs).

No login, entre como **Ana Ribeiro** (`admin`) ou **José** (`agricultor`) e abra **Minhas simulações**. Há dois casos de DEMONSTRAÇÃO: um viável com apoio e um desfavorável.

## O que tem

| Etapa | O que faz |
|---|---|
| 1 · Minha área | Pede só o essencial: nome, município/UF, bioma (com “não sei”), área total e a recuperar, atividade, condição, água, mão de obra e objetivo. Não pede CPF, documento nem mapa. |
| 2 · Plano | Modelos de referência (SAF do Cerrado, SAF de cacau e castanha, regeneração assistida), com compatibilidade por bioma, espécies candidatas, cronograma, pontos de avaliação técnica e comparação entre alternativas. |
| 3 · Custos e receitas | Itens editáveis (quantidade, unidade, preço, período, natureza, origem da premissa); trabalho da família fora do caixa; receitas com início, rampa e fim; cenários de referência e conservador com premissas visíveis; fluxo anual e acumulado; ano de retorno só com a venda de produtos. |
| 4 · Como financiar | Recurso próprio (sinalizando o que vem da atividade atual), apoio e empréstimo; só o confirmado entra no caixa; maior falta de caixa e ano; tabela SAC/Price que não gera parcela se faltar condição; caminhos de financiamento (o Floresta+ verificado em fonte oficial; os demais só como categoria). |
| 5 · Resumo | Resposta em linguagem simples, incertezas, premissas e limites, 3 próximos passos editáveis, impressão e PDF. |

Também foram corrigidos dois pontos da plataforma antiga: os totais da tela de projetos agora respeitam o filtro, e "hectares restaurados" passou a se chamar "hectares plantados".

## Documentação

- [docs/ARQUITETURA.md](docs/ARQUITETURA.md): arquitetura, modelo de dados, permissões e decisões
- [docs/INTEGRACOES.md](docs/INTEGRACOES.md): o que é real, o que depende de credencial e o que é demonstrativo
- [docs/ROTEIRO-DEMO.md](docs/ROTEIRO-DEMO.md): roteiro da banca (5 minutos, dois casos)
- [docs/METODOLOGIA-CARBONO.md](docs/METODOLOGIA-CARBONO.md): como a estimativa é calculada e seus limites

## Avisos

- Todo dado da base de demonstração é **fictício** e aparece com o selo DEMONSTRAÇÃO (nas telas e nos PDFs).
- A plataforma **não** é certificadora, **não** intermedeia investimentos e **não** promete retorno financeiro.
- O NDVI não é medida de carbono, e um foco de calor não é incêndio confirmado.
