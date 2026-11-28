# Roteiro de demonstração para a banca (cerca de 5 minutos)

Pergunta que o MVP responde: **“Quanto preciso investir para recuperar esta área, quais receitas produtivas posso estimar, quanto falta financiar e qual é o próximo passo?”**

Antes de começar: `python manage.py carregar_demo` (zera a base) e `python manage.py runserver`.
Entre como **Ana Ribeiro** (`admin`, senha `restaura2026`). Os dois casos são fictícios e aparecem com o selo DEMONSTRAÇÃO.

## Caso 1 · Sítio Vereda Nova (viável, com ajuda para começar)

| # | Tela | O que mostrar | O que dizer |
|---|---|---|---|
| 1 | **Minhas simulações** → *Sítio Vereda Nova* → etapa **1 · Minha área** | Os poucos campos: 5 de 100 ha, pastagem degradada, gado de leite, água e mão de obra da família | "Sem CPF, sem documento, sem desenhar mapa. Se ele não souber o bioma, marca ‘não sei’ e o sistema avisa em vez de adivinhar." |
| 2 | **2 · Plano** | Dois modelos lado a lado: SAF de frutíferas do Cerrado × regeneração natural assistida. Espécies com "ocorre no bioma?" e o selo "pendente de validação". | "Plano preliminar, não diagnóstico. O SAF custa mais e rende mais; a regeneração quase não gera renda. Áreas de APP e RL dependem de avaliação técnica." |
| 3 | **3 · Custos e receitas** | R$ 28,8 mil no ano 0 (R$ 5,8 mil/ha). O gráfico mostra a mandioca nos anos 1 e 2, nada nos anos 3 a 5 e o baru a partir do ano 6. O resultado acumulado vira positivo no ano 8. | "A árvore não produz no primeiro ano. O trabalho da família aparece à parte e não entra no caixa." Troque para **Conservador** e clique em Recalcular: o retorno vai para o ano 11. "As premissas estão aqui, visíveis e editáveis." |
| 4 | **4 · Como financiar** | Família R$ 12 mil (parte vem do leite, sinalizada), apoio confirmado R$ 10 mil, **faltam R$ 12,8 mil no ano 0**. O crédito na cooperativa está "pretendido", com condições hipotéticas, fora do caixa. | "Dinheiro pretendido não é dinheiro disponível. Empréstimo e doação cobrem a falta de caixa, mas não tornam o projeto rentável." Mostre o Floresta+ verificado e explique que ele paga **conservação**, não recuperação, e que as inscrições estão encerradas. |
| 5 | **5 · Resumo** | Parágrafo com a resposta, incertezas e 3 próximos passos com responsável e prazo. Clique em **PDF**. | "O produtor sai daqui com um documento para levar à cooperativa e à assistência técnica." |

## Caso 2 · Lote 14 · Gleba Serra Azul (desfavorável)

Abra o **Resumo** do segundo caso: SAF de cacau em 8 ha de solo exposto, sem água e sem mão de obra da família, horizonte de 8 anos.
- Investimento inicial de R$ 94 mil e **faltam R$ 100 mil**, com só R$ 3 mil confirmados.
- No cenário de referência, o investimento só se paga no último ano. **No conservador, não se paga.**
- A castanha só produz depois do horizonte. O empréstimo "sem proposta" não gera parcela, porque faltam as condições.

O que dizer: *"A plataforma também mostra quando a proposta precisa mudar: área menor, água garantida, outro modelo ou apoio não reembolsável antes de qualquer crédito."*

## Se perguntarem

- **Carbono?** Não entra no resultado. É uma possibilidade futura, que depende de elegibilidade, metodologia, validação, verificação, emissão e venda, sem garantia.
- **Satélite e IA?** Não estão ativos no MVP. O acompanhamento é feito por etapas realizadas e registros de campo. A integração com o Sentinel-2 fica como evolução.
- **De onde vêm os números?** São premissas demonstrativas, todas marcadas. A tela **Premissas e espécies** mostra a base, e cada valor pode ser trocado por orçamento local.
- **E o resto do sistema?** Certificação, mercado de carbono, inventários e mapas estão preservados em **Módulos técnicos (fora do MVP)**, fora do percurso principal.
