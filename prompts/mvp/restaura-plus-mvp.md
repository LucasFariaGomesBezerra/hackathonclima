# Prompt do MVP — Restaura+

Fonte: [docs/03-pesquisa-equipe/Hackathon_RestauraPlus_Conversa_e_Prompt.pdf](../../docs/03-pesquisa-equipe/Hackathon_RestauraPlus_Conversa_e_Prompt.pdf), Parte II (páginas 9–14).
Transcrito do PDF da equipe para poder ser colado direto numa IA de desenvolvimento.
Nome, paleta e stack são sugestões, não escolhas definitivas da equipe.
Cronograma: MVP no sábado (28/11); protótipo e pitch no domingo (29/11).

---

## 1. Papel e missão
Atue como engenheiro de software sênior, arquiteto de sistemas, especialista em UX/UI, geoprocessamento, sensoriamento remoto, inteligência artificial e produtos de tecnologia climática. Crie uma aplicação web funcional, responsiva, profissional e navegável chamada provisoriamente Restaura+. Não entregue apenas uma landing page ou uma descrição: implemente o fluxo de valor de ponta a ponta, com dados consistentes, interações funcionais e possibilidade de demonstração ao vivo.

## 2. Contexto do problema
O custo da restauração ambiental é imediato, enquanto seu retorno financeiro pode levar anos. Pequenos e médios produtores rurais de Mato Grosso enfrentam dificuldades para iniciar e manter projetos de recuperação e acessar recursos. Empresas financiadoras precisam de evidências de desempenho, rastreabilidade e transparência. A proposta é conectar as duas pontas, monitorar a recuperação por satélite e vincular incentivos financeiros a metas verificáveis. O desafio oficial é Finanças Verdes e Acesso a Recursos (desafio 03), e não apenas o monitoramento ambiental. O mercado de carbono é uma possibilidade adicional de receita futura, não uma garantia.

## 3. Objetivo geral e objetivo do MVP
**Objetivo geral:** facilitar o financiamento da restauração ambiental em Mato Grosso, conectando pequenos e médios produtores a empresas financiadoras e acompanhando os resultados ambientais ao longo do tempo.

**Objetivo do MVP:** demonstrar que um conjunto de evidências ambientais coletadas por satélite e interpretadas de maneira transparente pode apoiar a análise de metas de restauração e a gestão de incentivos financeiros progressivos.

**Hipótese a validar:** financiadores valorizariam evidências periódicas, comparáveis e acessíveis para acompanhar a recuperação e analisar o desembolso de parcelas; produtores valorizariam recursos iniciais e incentivos ao longo da recuperação.

**Cronograma do evento:** sábado, 28/11, validação e MVP; domingo, 29/11, protótipo e pitch. Entregue primeiro uma versão mínima utilizável para o teste de hoje, e deixe a arquitetura pronta para o refinamento visual e a demonstração de amanhã. Não condicione o fluxo principal à conclusão de funcionalidades secundárias.

## 4. Proposta de valor e diferencial
**Para o produtor:** recursos iniciais, acompanhamento acessível, alertas sobre possíveis falhas, menos dificuldade para organizar evidências e incentivos durante a recuperação. **Para o financiador:** carteira de projetos, rastreabilidade do investimento, qualidade dos dados, análise de metas e histórico de decisões.

**Diferencial a testar:** integração entre financiamento inicial, monitoramento geoespacial, alertas preventivos, verificação técnica e incentivos progressivos, com foco em pequenas e médias propriedades de MT. Considere a agregação de propriedades como evolução futura. Não afirme que satélites, IA ou carbono são inéditos: Acorn, MyFarmTrees, Agroforestree, Pachama/Carbon Direct, JERO, PREM e MapBiomas já atuam em partes desse mercado. Não declare superioridade sem validação.

Slogan sugerido: "Não recompensamos apenas quem planta. Recompensamos quem recupera a natureza."

## 5. Escopo de entrega e priorização
**Hoje:** implemente um caso de uso completo, de preferência uma área real selecionada no mapa, duas observações comparáveis ou um par demonstrativo explicitamente rotulado, histórico de NDVI, avaliação de uma meta, evidências e simulação de aprovação de parcela. Se dados reais não puderem ser integrados, mantenha o fluxo funcional com dados simulados e rotulados. Teste com um usuário potencial. **Amanhã:** refine o protótipo, adicione telas complementares, apresentação guiada e exportação de relatório se houver tempo.

**Quatro telas obrigatórias:** 1) visão geral/carteira, 2) monitoramento geoespacial, 3) análise ambiental e metas, 4) incentivos financeiros. Cadastro simples de área integrado ao fluxo. Outras páginas (carbono, relatórios, configurações) são secundárias. Não implemente integração bancária, emissão real de créditos, marketplace completo ou IA complexa se isso comprometer o MVP.

## 6. Arquitetura técnica
Use React ou Next.js, TypeScript, Tailwind CSS, componentes reutilizáveis, Leaflet ou MapLibre, Recharts e Lucide Icons. Supabase pode ser usado se disponível; caso contrário, utilize localStorage com camada de serviços e tipos bem definidos, permitindo futura troca por backend. Não dependa de serviços pagos nem exponha chaves no frontend. Crie módulos separados para mapas, observações ambientais, regras analíticas, metas, financiamento, relatórios e persistência. Garanta que a aplicação possa ser executada localmente. Escolha tecnologias compatíveis com o ambiente de implementação, documentando qualquer substituição.

## 7. Identidade visual e usabilidade
Interface em português brasileiro, inspirada em sistemas profissionais de geotecnologia e finanças. Use tipografia Inter ou equivalente. Paleta sugerida: verde floresta #174C3C, verde esmeralda #24A36D, verde claro #DCEFE5, branco natural #F8FAF8, grafite #18221F, cinza #64748B, amarelo #EAB308 e vermelho #DC2626. Layout com menu lateral recolhível, hierarquia clara, mapas em destaque, gráficos legíveis, cards discretos, contraste acessível, foco de teclado, responsividade e estados de carregamento, vazio e erro. Evite excesso de gradientes, decoração genérica e botões que não funcionam. O status não deve depender apenas de cor.

## 8. Perfis e permissões
Dois perfis demonstrativos alternáveis: produtor rural (cadastrar área, consultar evolução, metas, evidências, alertas e incentivos) e empresa financiadora (acompanhar carteira, consultar evidências, avaliar metas e simular aprovação ou revisão). Registre quem realizou cada ação. Em produção, implementar autenticação e autorização no servidor; não apresente um seletor local como controle de segurança real.

## 9. Dashboard principal
Exiba propriedades cadastradas, hectares monitorados, projetos ativos, recursos contratados, liberados e pendentes, metas verificadas e alertas. Mapa de Mato Grosso com localização dos projetos. Filtros por município, bioma, situação ambiental e financeira. Gráficos de evolução da vegetação e execução financeira. Ao selecionar projeto, encaminhe para seu monitoramento. Todos os totais devem ser derivados dos dados cadastrados, não números estáticos contraditórios.

## 10. Cadastro e delimitação
Campos: nome do projeto/propriedade, responsável fictício ou autorizado, município/UF, bioma, área total e em restauração, tipo (APP, Reserva Legal ou outra), situação declarada do CAR, método de restauração, data de início, orçamento, financiador, coordenadas e polígono. Permita desenhar/editar polígono, salvar GeoJSON e calcular área aproximada em hectares com método geodésico (ex.: Turf.js). Valide geometria, valores e unidades. Permita escolher um projeto exemplo para a demonstração rápida. Não atribua passivo ambiental, titularidade ou histórico de restauração a imóveis reais sem confirmação.

## 11. Monitoramento por satélite — funcionalidade central
Apresente mapa interativo, camada de imagem, polígono, zoom, legenda, seleção de datas e comparador antes/depois com slider e sincronização espacial. Compare exatamente a mesma área, mesma escala e períodos equivalentes quando possível. Preferir Sentinel-2 L2A (bandas apropriadas), por fonte autorizada, como Copernicus Data Space ou Google Earth Engine, conforme acesso disponível. Implemente uma interface de provedores para suportar futura integração. Diferencie mapa-base de imagem temporal analisada. Registre fonte, data, resolução, qualidade e cobertura válida. Não invente datas nem apresente imagens de lugares distintos como antes/depois. Se não houver acesso, use um cenário sintético claramente rotulado, com dados locais e interface funcional. Disponibilize uma demonstração offline; não prometa imagens reais se elas não foram obtidas.

## 12. Indicadores ambientais
Implemente NDVI = (NIR - RED) / (NIR + RED). Para Sentinel-2, prefira B8 e B4, observando escala e ajustes radiométricos. Trate divisão por zero, valores ausentes, pixels inválidos, nuvens e sombras. Exiba NDVI médio inicial e atual, variação, série temporal, data da última observação, percentual de pixels válidos, qualidade e incerteza. Compare sazonalidade e evite interpretar variação sazonal como restauração. Avise sobre resolução espacial em áreas pequenas/estreitas. NDVI mede resposta espectral relacionada à vegetação; não comprova espécie nativa, sobrevivência individual, biodiversidade, biomassa ou carbono certificado. EVI, NDMI, NBR e biomassa são extensões futuras, não exigências deste MVP.

## 13. Análise inteligente e alertas
Crie classificação explicável: evolução compatível com a meta; necessita acompanhamento; possível problema ambiental; dados insuficientes. Mostre os dados utilizados, critérios, nível de qualidade e possíveis interpretações. Exemplo: "O índice apresentou tendência favorável em observações comparáveis. É necessária avaliação complementar para confirmar a recuperação de vegetação nativa." No MVP use regras configuráveis e transparentes caso não exista modelo de IA treinado; rotule como análise por regras, não como IA real. Prepare uma interface futura para modelos de aprendizado de máquina. Alertas devem recomendar inspeção de campo, nova imagem ou revisão técnica, e nunca determinar automaticamente a perda de pagamento.

## 14. Metas ambientais e evidências
Cada meta deve incluir nome, descrição, prazo, indicador, condição definida pelo projeto, fontes de evidência, responsável pela revisão, status, parcela vinculada e histórico. Exemplos: implantação comprovada, controle de fatores de degradação, estabelecimento da vegetação, evolução compatível com plano, avaliação técnica concluída. Considere bioma, método de restauração e condições locais. Não adote limiares universais de NDVI. Permita registrar fotografias georreferenciadas, relatório técnico e observações de campo, reais autorizados ou simulados com identificação. Dados insuficientes exigem revisão, não reprovação automática. Permita distinguir evidência remota de verificação técnica.

## 15. Financiamento progressivo
Cada projeto contém empresa financiadora, produtor, valor contratado, saldo, parcelas, metas, cronograma, evidências e histórico. Exemplo fictício de R$ 50.000: R$ 20.000 de implantação; R$ 10.000 de estabelecimento; R$ 10.000 de evolução; R$ 10.000 de consolidação de metas. Exiba linha do tempo financeira. Estados: aguardando monitoramento, dados insuficientes, em análise técnica, elegível para aprovação, aprovada, liberada em simulação, revisão necessária. Não confunda aprovado com efetivamente liberado. Permita avaliar evidências, aprovar, solicitar revisão e simular desembolso com confirmação explícita. Atualize saldo e histórico de forma consistente e impeça duplicidade de pagamento. Não execute transações reais nem prometa crédito. O desembolso depende de revisão humana, condições contratuais e avaliação técnica, nunca exclusivamente de satélite ou IA. Preveja tratamento de eventos climáticos e necessidade de replanejamento de metas, sem punição automática ao produtor.

## 16. Painel do financiador
Mostre carteira de investimentos, produtores beneficiados, área monitorada, distribuição regional, metas, alertas, parcelas pendentes e histórico. Central de evidências: imagens, indicadores, qualidade, documentos, observações técnicas, decisão e registro de auditoria. Permita selecionar projeto e ver lado a lado o resultado ambiental e a parcela correspondente. O financiador deve compreender por que a parcela precisa de revisão ou está apta à análise de aprovação.

## 17. Potencial de carbono (secundário)
Mostre área, bioma, estágio, técnica e etapas de elegibilidade. Diferencie potencial de remoção, remoção quantificada, remoção verificada e créditos emitidos. Não converta NDVI diretamente em toneladas de carbono. Não invente créditos, certificação ou receita garantida. Explique que metodologias, adicionalidade (inclusive em restauração legalmente obrigatória), permanência, titularidade, dupla contagem, validação e verificação independentes devem ser avaliadas. Financiamento por resultados não equivale a compra de créditos de carbono. Qualquer estimativa ilustrativa exige premissas e rótulo. No MVP, basta exibir esse caminho futuro, sem simular emissão oficial.

## 18. Relatório e exportação (secundário)
Gere relatório por projeto: identificação, mapa, área, bioma, período, fonte e qualidade da imagem, comparação temporal, indicadores, metas, alertas, recomendações, situação financeira e limitações. Versão para impressão/exportação em PDF, se possível. Diferencie informações reais e simuladas; não apresente como laudo ou certificação oficial.

## 19. Dados de demonstração
Crie três projetos fictícios, sem CPF ou titulares reais: Projeto Juruena (Colniza, Amazônia, 10 ha, R$ 50.000, tendência favorável); Cerrado Vivo (Paranatinga, Cerrado, 18 ha, R$ 75.000, acompanhamento); Raízes do Pantanal (Poconé, Pantanal, 8 ha, R$ 40.000, dados insuficientes ou possível problema). Total demonstrativo: 36 ha e R$ 165.000 contratados. Use cenários e séries sintéticas coerentes e identificados. Para dados satelitais reais, use uma área de estudo separada ou claramente identificada e não associe a um contrato fictício como se fosse real. Inclua um projeto de teste com parcela pendente para demonstrar a aprovação. Adicione ação de restaurar os dados de demonstração com confirmação.

## 20. Modelo de dados e consistência
Entidades: usuário/perfil, produtor, empresa, propriedade, projeto, geometria, observação de satélite, indicador, qualidade, meta, evidência, contrato, parcela, alerta, relatório, auditoria. Use IDs estáveis e relacionamento explícito. Derive totais, status e saldos de uma única fonte de dados. Persistir alterações localmente ou no backend configurado. Use números inteiros em centavos para valores monetários e formatação pt-BR; datas com referência temporal clara. Valide entradas, evite registros inválidos e trate erros de rede.

## 21. Segurança e transparência
Não exponha segredos nem dados pessoais. Não simule autenticação como segurança efetiva. Valide entradas. Identifique dados sintéticos, regras demonstrativas e limitações. Não realize pagamentos nem emita créditos. Não afirme que dados remotos comprovam recuperação ecológica integral. Documente permissões e registre ações simuladas. Em produção, exigir revisão de segurança, privacidade, LGPD, contratos e avaliação profissional.

## 22. Validação do MVP hoje
Prepare roteiro de teste: (a) produtor escolhe uma área e entende a evolução e as metas; (b) técnico avalia se o indicador e as evidências são úteis e suas limitações; (c) financiador identifica as evidências e decide se uma parcela está apta à revisão. Registre tempo, tarefas concluídas, erros, dúvidas e interesse em piloto. Pergunte sobre processo atual, custo de acompanhamento, condições de financiamento e critérios de pagamento. Não invente entrevistas ou métricas. Inclua um formulário simples de feedback se não comprometer o fluxo principal. O teste valida utilidade inicial, não aprovação de crédito ou eficácia ambiental de longo prazo.

## 23. Modo demonstração para domingo
Crie botão "Iniciar demonstração" ou um fluxo inicial pronto. Sequência de aproximadamente três minutos: abrir dashboard; selecionar projeto; mostrar polígono; comparar duas datas; ler gráfico NDVI e qualidade; interpretar tendência; revisar meta e evidências; alternar para financiador; simular aprovação/desembolso; mostrar saldo atualizado e histórico; abrir relatório ou resumo. O fluxo principal deve funcionar mesmo se a rede falhar, com modo demonstrativo claramente identificado. Ofereça um cenário alternativo com dados insuficientes para provar que o sistema não aprova tudo automaticamente.

## 24. Critérios de aceitação do MVP
- Aplicação inicia sem erro e navega pelas quatro telas essenciais.
- Área é selecionável, delimitada e identificada; geometria e área fazem sentido.
- Comparação temporal funciona; fonte/datas e modo real ou sintético são explícitos.
- Indicadores, gráfico e qualidade são consistentes; análise explica seus critérios.
- Metas e evidências estão vinculadas às parcelas correspondentes.
- Perfil financiador consegue revisar, aprovar e simular desembolso com confirmação.
- Saldo e histórico se atualizam; pagamento duplicado é bloqueado.
- Caso de dados insuficientes não resulta em pagamento automático.
- Dados persistem e podem ser restaurados para a demo.
- Layout funciona em computador e celular; botões principais funcionam.
- Nenhuma afirmação falsa de IA, certificação, pagamento real ou crédito emitido.

## 25. Roadmap futuro
Após validação: integração real com catálogos de satélite; monitoramento periódico; calibração com campo; modelos de IA treinados; painel de cooperativas; agregação de propriedades; integração com sistemas ambientais autorizados; gestão de contratos; APIs financeiras; auditoria; avaliação metodológica e parceiros de carbono. Não desenvolva tudo agora. Valide se o comprador é empresa financiadora, cooperativa ou outro intermediário; possíveis receitas incluem assinatura B2B e monitoramento por hectare, ainda como hipóteses.

## 26. Instrução final para a IA de desenvolvimento
Implemente primeiro o fluxo de valor completo em uma fatia pequena, depois as telas e refinamentos. Teste a aplicação e corrija erros. Entregue o código, README com instruções de execução, configuração de integrações, fontes, premissas e limitações, e uma lista honesta de funcionalidades reais, simuladas e futuras. Não entregue apenas mockups estáticos. Se algum requisito não for viável no ambiente, mantenha o restante funcionando e descreva o bloqueio. Priorize a demonstração de que evidências ambientais podem fundamentar incentivos financeiros e tornar a restauração mais acompanhável e financiável.

> Financiar a recuperação. Monitorar a evolução. Verificar os resultados. Recompensar o impacto.
