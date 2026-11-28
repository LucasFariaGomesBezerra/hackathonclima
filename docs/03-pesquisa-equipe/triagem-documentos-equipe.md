# Triagem dos documentos da equipe (28/11/2026)

Dois PDFs gerados pela equipe foram analisados e arquivados. Abaixo: o que cada um traz, onde ficou e o que exige atenção.

## 1. Documentação mestra
**Arquivo:** [Documentacao_mestra_Hackathon_Clima_2026-11-28.pdf](Documentacao_mestra_Hackathon_Clima_2026-11-28.pdf) (33 págs.)

**O que é:** memória e base de decisão do projeto até 28/11. Ela separa o que foi confirmado, o que foi proposto e o que é hipótese ou pendência. As citações usam códigos: P01–P06 para as oficinas, C01–C10 para as conversas e A01 para a compilação anterior.

**Conteúdo útil:**
| Seção | Para que serve |
|---|---|
| 4 — Três desafios | Enquadramento: desafios 2 e 3, com o 1 como apoio |
| 7 — Canvas do problema provisório | Base para os campos 1.1/1.2/2.x do canvas |
| 8 — Papéis (usuário, pagador, decisor, executor, beneficiário) | Responder "quem usa e quem paga" |
| 10 — Requisitos RF01–RF08 e RN01–RN06 | Requisitos do MVP de simulador (alternativa ao Restaura+) |
| 14 — Mecanismos de financiamento (oficina P05) | Pronaf, Pronampe, MT Garante, REM MT, Centelha etc. |
| 17 — Plano de validação, hipóteses H01–H06 | Meta: ≥10 conversas, ≥30 formulários, ≥5 testes |
| 19/20 — Fichas de indicadores | Indicador ambiental (sobrevivência) e social (compras locais) |
| 22 — Pitch em 7 blocos + perguntas da banca | Roteiro do pitch |
| Anexo A — Instrumentos | Roteiro de entrevista, registro de evidências, roteiro de teste |

**Atenção:**
- O documento diz que **não há prazo oficial de entrega** (seções 3 e 23). Isso está desatualizado: o Manual do Participante ([docs/01-evento](../01-evento/)) define a entrega final em **29/11 às 11h30** e o pitch às 13h30, com deck de 3 min.
- Ele ainda trata como abertas a escolha entre os desafios 2 e 3 e a escolha do MVP. O PDF Restaura+ (abaixo) registra as duas decisões depois: **desafio 03** e **MVP de monitoramento por satélite**.
- O documento cita as 6 oficinas (P02–P06). Elas **não estão no repositório**, porque os originais ficaram no computador de outro integrante. Se possível, soltar os PDFs em `entrada/` para serem triados para `docs/01-evento/`.

## 2. Restaura+: registro da conversa e prompt do MVP
**Arquivo:** [Hackathon_RestauraPlus_Conversa_e_Prompt.pdf](Hackathon_RestauraPlus_Conversa_e_Prompt.pdf) (46 págs.)

**O que é:**
- **Parte I:** registro cronológico em 19 etapas (pesquisa territorial, conceitos, validação, concorrentes, decisões).
- **Parte II:** prompt de 26 tópicos para construir o MVP.
- **Parte III:** links e fotos de anotações das palestras.
- **Anexos:** cópias do deck oficial de desafios e do nosso [docs/04-canvas/2.3-quem-ja-atua.pdf](../04-canvas/2.3-quem-ja-atua.pdf). As duas cópias já existem no repositório.

**Decisões registradas (as mais recentes da equipe):**
1. **Desafio 03, Finanças Verdes**, confirmado. O enquadramento inicial como restauração (desafio 02) foi corrigido.
2. **MVP: Restaura+.** O fluxo é financiamento inicial → monitoramento por satélite (NDVI/Sentinel-2) → metas verificadas → liberação progressiva de parcelas. O carbono fica como possibilidade futura.
3. **Modelo:** hipótese B2B2C (empresa, cooperativa ou financiador paga; produtor usa).
4. **Cronograma:** MVP no sábado; protótipo e pitch no domingo.

**Extraído para uso direto:** o prompt da Parte II foi transcrito em [prompts/mvp/restaura-plus-mvp.md](../../prompts/mvp/restaura-plus-mvp.md).

**Material reaproveitável:**
- Etapas 01–05: dados territoriais de MT para o tópico 1.2. Exemplos: passivo de 4,96 mi ha (Observa-MT) e desmatamento por bioma (MapBiomas).
- Etapas 13–16: concorrentes e programas para o slide de mercado. Exemplos: Acorn, MyFarmTrees, Agroforestree, PREM/Agrotools, REM-MT, Mercuria/PCI.
- Etapa 15: diferenciação em três pilares: financiar, monitorar, recompensar.

**Atenção:**
- O próprio PDF avisa que os números das etapas 01–05, 13, 14 e 16 **não foram reverificados**. Conferir na fonte antes de citar no pitch.
- O MVP Restaura+ **substitui** as ideias anteriores de "pré-diagnóstico / RestauraFin", incluindo a sugestão "Diagnóstico de financiabilidade" feita nesta sessão. O diagnóstico pode voltar como tela de cadastro (tópico 10 do prompt), sem ser o centro do MVP.
- As páginas 18, 20 e 22 do PDF estão em branco (só legenda). Não falta conteúdo.

## Onde ficou cada coisa
Veja o índice geral no [README da raiz](../../README.md).
