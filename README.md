# Restaura+ · Hackathon de Clima Cuiabá 2026

Equipe de 5 pessoas · **Desafio 03: Finanças verdes e acesso a recursos**.

Pergunta norteadora: *como transformar pequenos projetos de recuperação em ativos que bancos e investidores consigam financiar?*

Solução: **Restaura+**. Financiamento da restauração liberado em parcelas conforme metas ambientais verificadas por satélite e por técnico em campo.

## Prazos (domingo 29/11)
- **11h30:** entrega final.
- **13h30:** pitch, com deck de 3 min.
- **15h45:** premiação.

## Onde está cada coisa

```
entrada/                      caixa de entrada: solte arquivos novos aqui (veja entrada/README.md)
docs/
  01-evento/                  material oficial: manual do participante e deck dos 3 desafios
  02-desafio/                 resumo do desafio 03
  03-pesquisa-equipe/         pesquisa e registros da equipe + triagem dos documentos
  04-canvas/                  respostas do canvas (HTML editável + PDF)
  05-referencias/             editais e referências externas, uma subpasta por assunto
  06-pitch/                   apresentação final (PDF) e roteiro de fala
prompts/
  git/                        fluxo de commit (commit-lucas) e pull
  mvp/                        prompts do MVP (v2 em uso; v1 histórico)
mvp/                          MVP v2: plataforma Django (v1 em React arquivado em mvp/_antigo/)
```

### Documentos principais
| Preciso de... | Arquivo |
|---|---|
| Regras, agenda e prazos do evento | [docs/01-evento/Manual_Participante_HackathonMT_2026.pdf](docs/01-evento/Manual_Participante_HackathonMT_2026.pdf) |
| Os 3 desafios oficiais | [docs/01-evento/Problemas_Hackathon_Cuiaba_2026_Apresentacao_geral.pdf](docs/01-evento/Problemas_Hackathon_Cuiaba_2026_Apresentacao_geral.pdf) |
| Nosso desafio, resumido | [docs/02-desafio/desafio-03-financas-verdes.md](docs/02-desafio/desafio-03-financas-verdes.md) |
| Conversas com produtores (anonimizadas) | [docs/03-pesquisa-equipe/conversas-produtores.md](docs/03-pesquisa-equipe/conversas-produtores.md) |
| O que cada documento da equipe traz | [docs/03-pesquisa-equipe/triagem-documentos-equipe.md](docs/03-pesquisa-equipe/triagem-documentos-equipe.md) |
| Memória de decisões e hipóteses | [docs/03-pesquisa-equipe/Documentacao_mestra_Hackathon_Clima_2026-11-28.pdf](docs/03-pesquisa-equipe/Documentacao_mestra_Hackathon_Clima_2026-11-28.pdf) |
| Como chegamos ao Restaura+ | [docs/03-pesquisa-equipe/Hackathon_RestauraPlus_Conversa_e_Prompt.pdf](docs/03-pesquisa-equipe/Hackathon_RestauraPlus_Conversa_e_Prompt.pdf) |
| Visão completa da plataforma (5 módulos, carbono, roadmap, riscos) | [docs/03-pesquisa-equipe/Documento_Detalhado_Plataforma_Restauracao_Carbono_MVP.pdf](docs/03-pesquisa-equipe/Documento_Detalhado_Plataforma_Restauracao_Carbono_MVP.pdf) |
| Pesquisa inicial (espécies, simulador) | [docs/03-pesquisa-equipe/Hackathon_de_Clima_Conversa_e_Plano.pdf](docs/03-pesquisa-equipe/Hackathon_de_Clima_Conversa_e_Plano.pdf) |
| **Canvas: todos os post-its numa folha** | [docs/04-canvas/canvas-resumo.pdf](docs/04-canvas/canvas-resumo.pdf) |
| Canvas, uma resposta por PDF | [docs/04-canvas/](docs/04-canvas/): `0-minha-ideia`, `1.1`, `1.2`, `2.1`, `2.2`, `2.3`, `2.4` (fontes HTML em `html/`) |
| Edital Floresta+ Amazônia (PSA), resumido | [docs/05-referencias/floresta-mais-amazonia/resumo.md](docs/05-referencias/floresta-mais-amazonia/resumo.md) |
| **Prompt do MVP enxuto (simulador, em uso)** | [prompts/mvp/mvp-enxuto-simulador.md](prompts/mvp/mvp-enxuto-simulador.md) |
| Prompt da plataforma completa (preservada fora do MVP) | [prompts/mvp/plataforma-restauracao-carbono-mvp.md](prompts/mvp/plataforma-restauracao-carbono-mvp.md) |
| Prompt do MVP v1 (histórico) | [prompts/mvp/restaura-plus-mvp.md](prompts/mvp/restaura-plus-mvp.md) |
| **Apresentação do pitch (5 slides, 4 min)** | [docs/06-pitch/Restaura+_Pitch_Desafio03.pdf](docs/06-pitch/Restaura+_Pitch_Desafio03.pdf) · [roteiro de fala](docs/06-pitch/roteiro-de-fala.md) · [avaliação da banca](docs/06-pitch/avaliacao-banca.md) |
| **Roteiro da demonstração ao vivo** | [mvp/docs/ROTEIRO-DEMO.md](mvp/docs/ROTEIRO-DEMO.md) |
| Arquitetura, integrações e metodologia de carbono do MVP | [mvp/docs/](mvp/docs/) |

### Código
O MVP fica em [mvp/](mvp/): simulador em 5 etapas (área → plano → custos e receitas → como financiar → resumo), em Django. A plataforma completa continua no código, fora da navegação principal.
O [mvp/README.md](mvp/README.md) traz instalação, contas de demonstração e links para arquitetura, integrações e roteiro.

```bash
cd mvp
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate && python manage.py carregar_demo
python manage.py runserver        # http://127.0.0.1:8000 · senha das contas demo: restaura2026
```

### Git
Siga o [prompts/git/commit-lucas.md](prompts/git/commit-lucas.md). Trabalhe sempre na `main` e nunca abra branch nova.
