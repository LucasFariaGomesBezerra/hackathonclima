# Prompt: MVP enxuto do Restaura+ (simulador econômico da recuperação)

> Prompt enviado pela equipe em 28/11/2026. Versão condensada: todos os requisitos foram mantidos, mas o texto foi encurtado.
> Implementação: [../../mvp/](../../mvp/) (app `apps/simulador`). Substitui como percurso principal o [prompt da plataforma completa](plataforma-restauracao-carbono-mvp.md), cujos módulos foram preservados fora da navegação.

## Objetivo
Adaptar o projeto existente a um MVP enxuto para a banca. Implementar, não só planejar. Examinar a estrutura e reaproveitar componentes; preservar dados e funções antigas, tirando módulos secundários da navegação sem migrações destrutivas; não trocar a tecnologia.

**Público:** pequenos produtores rurais, com foco inicial em MT. **Problema:** tornar economicamente viável a recuperação de áreas degradadas. **Pergunta:** “Quanto preciso investir para recuperar esta área, quais receitas produtivas posso estimar, quanto falta financiar e qual é o próximo passo?” Sem prometer rentabilidade, financiamento, regularização ou créditos de carbono.

## Fluxo em 5 etapas
1. **Minha área:** nome, município/UF, bioma (com “não sei”), área total e a recuperar, atividade atual, condição (pastagem degradada, solo exposto, outra), água e mão de obra familiar (com “não sei”), objetivo. Sem CPF, documentos ou polígono; mapa opcional. Não deduzir bioma pela UF; não apresentar diagnóstico ou autorização.
2. **Plano:** modelo, espécies candidatas, etapas, quantidades e cronograma, pontos de avaliação técnica; comparar duas alternativas (ex.: SAF × regeneração assistida) quando houver dados, sem forçar. Por espécie: nome, uso produtivo, compatibilidade regional, premissas. Nativa do Brasil ≠ adequada a qualquer região. Base pequena e revisável; dados sem fonte marcados como demonstrativos; não inventar referências. Avisar que APP/RL e usos produtivos dependem de avaliação técnica.
3. **Custos e receitas (centro):** custos de mudas, preparo, cercamento, mão de obra, insumos, assistência, manutenção/replantio e outros, cada um com quantidade, unidade, preço, período; subtotal e custo/ha; separar desembolso de trabalho familiar ou bens, sem dupla contagem. Receitas com produto, início, quantidade, preço e custos de colheita/processamento/venda; sem produção imediata; horizonte configurável com aviso se não alcançar a produção. Mostrar investimento inicial, manutenção/ano, receita bruta, resultado operacional, fluxo anual e acumulado, necessidade de financiamento. Separar receita, recursos próprios, apoio, empréstimo, principal e juros. Cenários conservador e de referência com premissas visíveis e editáveis. Retorno sem contar doação ou empréstimo como lucro; avisar se não se recupera. Renda da atividade atual não é receita da recuperação.
4. **Como financiar:** quanto o produtor aporta e quando, apoio confirmado, quanto falta, quando ocorre a maior falta. Pretendido não é dinheiro disponível. Caminhos: apoio não reembolsável, editais, PSA, cooperativas e crédito rural, associações e ATER. Oportunidade real com fonte oficial, data de verificação, abrangência, requisitos, documentos e próximo passo; sem verificação, só a categoria ou exemplo demonstrativo. Empréstimo: taxa, periodicidade, prazo, carência e forma de pagamento; explicar a convenção; incluir no fluxo; sem condição, sem parcela. Sem movimentação financeira nem envio de propostas.
5. **Resumo:** área, alternativa, espécies, etapas, custos e receitas, recursos e necessidade, incertezas, 3 próximos passos; voltar e editar sem perder trabalho; versão para impressão/PDF com demonstrativos, data, premissas e limitações.

## Carbono, satélite e IA
Fora do centro. Carbono não entra no cenário econômico; apenas possibilidade futura condicionada a elegibilidade, metodologia, validação, verificação, emissão e venda; não converter área ou NDVI em créditos; não prometer recebimentos. Satélite e IA: não simular integração; apresentar como evolução; priorizar etapas, registros de campo e evidências; mapa de fundo não é monitoramento.

## Simplificação
Tirar da navegação principal: mercado/transações de carbono, certificação, auditoras e padrões, inventários detalhados, painéis técnicos sem utilidade para a decisão, integrações para desenvolvedores. Preservar fora do percurso. Administração mínima: propriedades e planos, premissas e espécies, próximos passos, dados demonstrativos × reais. Sem nova estrutura de permissões.

## Demonstração e qualidade
Caso fictício completo marcado DEMONSTRAÇÃO (situação, plano, custos e receitas, falta de recursos, caminho e próximo passo) e um cenário desfavorável. Validar: área a recuperar ≤ total; valores inválidos; períodos coerentes; receitas só a partir do período; distinção empréstimo/receita/doação; sem dupla contagem; recálculo; totais coerentes com filtros (corrigir os totais da tela de projetos filtrada por “Buscando apoio”); percurso no celular e no desktop. Não chamar “hectares plantados” de “hectares restaurados”.

## Entrega
Primeiro, um resumo do que será reaproveitado, do que sai da navegação e das mudanças. Depois: resumo do implementado, instruções, percurso para a banca, testes e resultados, limitações.
