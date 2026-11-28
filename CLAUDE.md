# Instruções para o Claude neste repositório

Projeto do Hackathon de Clima Cuiabá 2026, Desafio 03 (Finanças verdes). A solução é o **Restaura+**. O índice geral está no [README.md](README.md).

## Organização: regra obrigatória
- `entrada/` é **só caixa de entrada**. Sempre que houver arquivo novo lá:
  1. Ler o arquivo inteiro.
  2. Classificar e mover para o destino, conforme a tabela em [entrada/README.md](entrada/README.md).
  3. Escrever um resumo `.md` ao lado, quando o documento for longo ou externo.
  4. Atualizar a tabela "Documentos principais" do README da raiz.
  5. Deixar `entrada/` só com o README.
- Documentos vão em `docs/NN-categoria/`. Referências externas vão em `docs/05-referencias/<assunto>/`.
- Prompts reutilizáveis vão em `prompts/<tema>/`. O código fica em `mvp/`.
- Ao mover arquivos, procurar e corrigir caminhos antigos em `.md` e `.html`. Se um HTML mudar, regenerar o PDF correspondente.

## Convenções
- Todo texto é em português brasileiro.
- Nos documentos, marcar a origem de cada informação com três selos: **EVENTO** (material oficial), **PESQUISA DA EQUIPE** e **CONFERIR** (não verificado).
- No MVP, todo dado fictício precisa estar rotulado como simulado. Não inventar entrevistas, métricas nem resultados.
- Gerar PDF a partir de HTML com o Edge headless:
  `"/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="<caminho-windows>.pdf" "file:///<caminho>.html"`
- Git: fluxo em [prompts/git/commit-lucas.md](prompts/git/commit-lucas.md). Usar sempre a `main` e nunca abrir branch nova. Fazer commit só quando o usuário pedir.
