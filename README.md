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
prompts/
  git/                        fluxo de commit (commit-lucas) e pull
  mvp/                        prompt do MVP Restaura+
mvp/                          código do protótipo (React + TypeScript + Vite)
```

### Documentos principais
| Preciso de... | Arquivo |
|---|---|
| Regras, agenda e prazos do evento | [docs/01-evento/Manual_Participante_HackathonMT_2026.pdf](docs/01-evento/Manual_Participante_HackathonMT_2026.pdf) |
| Os 3 desafios oficiais | [docs/01-evento/Problemas_Hackathon_Cuiaba_2026_Apresentacao_geral.pdf](docs/01-evento/Problemas_Hackathon_Cuiaba_2026_Apresentacao_geral.pdf) |
| Nosso desafio, resumido | [docs/02-desafio/desafio-03-financas-verdes.md](docs/02-desafio/desafio-03-financas-verdes.md) |
| O que cada documento da equipe traz | [docs/03-pesquisa-equipe/triagem-documentos-equipe.md](docs/03-pesquisa-equipe/triagem-documentos-equipe.md) |
| Memória de decisões e hipóteses | [docs/03-pesquisa-equipe/Documentacao_mestra_Hackathon_Clima_2026-11-28.pdf](docs/03-pesquisa-equipe/Documentacao_mestra_Hackathon_Clima_2026-11-28.pdf) |
| Como chegamos ao Restaura+ | [docs/03-pesquisa-equipe/Hackathon_RestauraPlus_Conversa_e_Prompt.pdf](docs/03-pesquisa-equipe/Hackathon_RestauraPlus_Conversa_e_Prompt.pdf) |
| Pesquisa inicial (espécies, simulador) | [docs/03-pesquisa-equipe/Hackathon_de_Clima_Conversa_e_Plano.pdf](docs/03-pesquisa-equipe/Hackathon_de_Clima_Conversa_e_Plano.pdf) |
| Canvas 2.3: quem já atua | [docs/04-canvas/2.3-quem-ja-atua.pdf](docs/04-canvas/2.3-quem-ja-atua.pdf) |
| Edital Floresta+ Amazônia (PSA), resumido | [docs/05-referencias/floresta-mais-amazonia/resumo.md](docs/05-referencias/floresta-mais-amazonia/resumo.md) |
| Prompt do MVP | [prompts/mvp/restaura-plus-mvp.md](prompts/mvp/restaura-plus-mvp.md) |

### Código
O protótipo fica em [mvp/](mvp/). O [mvp/README.md](mvp/README.md) traz:
- como rodar;
- o roteiro da demo de 3 minutos;
- o que é real, o que é simulado e o que fica para o futuro.

```bash
cd mvp && npm install && npm run dev
```

### Git
Siga o [prompts/git/commit-lucas.md](prompts/git/commit-lucas.md). Trabalhe sempre na `main` e nunca abra branch nova.
