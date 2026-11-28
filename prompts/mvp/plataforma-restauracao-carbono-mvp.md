# Prompt: MVP v2, plataforma de restauração produtiva e mercado de carbono

> Prompt enviado pela equipe em 28/11/2026. Versão condensada: todos os requisitos foram mantidos, mas o texto foi encurtado. Ele substitui o [restaura-plus-mvp.md](restaura-plus-mvp.md), que originou o MVP v1 (arquivado em `mvp/_antigo/`).
> Implementação: [../../mvp/](../../mvp/).

---

# PROMPT — DESENVOLVIMENTO DO MVP | PLATAFORMA DE RESTAURAÇÃO PRODUTIVA E MERCADO DE CARBONO

Atue como um desenvolvedor Full Stack Sênior, arquiteto de software, especialista em UX/UI e engenheiro de soluções ambientais.

Sua missão é PROJETAR E DESENVOLVER um MVP funcional de uma plataforma de tecnologia ambiental que conecte pequenos agricultores, empresas, bancos, fundações e investidores em um ecossistema de restauração produtiva, monitoramento ambiental e geração de créditos de carbono certificados.

Não quero apenas um protótipo de telas, um dashboard estático ou uma landing page. Quero um sistema navegável, com banco de dados, operações funcionais, cadastros, edição, visualizações, indicadores e fluxos integrados.

O projeto será apresentado em um hackathon. Portanto, precisa demonstrar claramente o problema, a solução, o funcionamento e o impacto que a plataforma pretende gerar.

## 1. Conceito do produto

A plataforma tem como objetivo conectar três agentes:

1. Agricultores que precisam de recursos para recuperar áreas degradadas e desenvolver atividades de restauração produtiva.
2. Empresas, bancos e fundações que desejam financiar iniciativas ambientais e acompanhar os resultados dos seus investimentos.
3. O mercado de carbono, que permite que projetos elegíveis sejam estruturados, certificados por entidades independentes e tenham seus créditos comercializados.

A plataforma deve integrar: cadastro e georreferenciamento de propriedades; diagnóstico ambiental; monitoramento por satélite; prevenção e acompanhamento de queimadas; gestão de restauração produtiva; mensuração preliminar de carbono; gestão de investimentos e financiamentos; preparação documental para certificação; gestão de créditos certificados; comercialização e rastreabilidade financeira.

Fluxo principal: INVESTIMENTO → RESTAURAÇÃO → MONITORAMENTO → VERIFICAÇÃO → CRÉDITOS CERTIFICADOS → COMERCIALIZAÇÃO → DISTRIBUIÇÃO DE RECEITAS → REINVESTIMENTO.

Foco inicial: propriedades rurais de Mato Grosso, com expansão possível para outros estados e biomas.

## 2. Identidade visual e experiência

Interface moderna, sofisticada e profissional (Climate Tech, AgTech, Environmental Intelligence, FinTech). Verde-floresta como cor principal; verdes naturais como secundárias; fundo claro; superfícies em branco, cinza-claro e neutros; textos em verde muito escuro ou grafite; detalhes em verde-limão para indicadores; mapas e gráficos com boa hierarquia; ícones minimalistas; tipografia moderna e legível.

Não quero: aparência de template genérico, excesso de gradientes, botões exageradamente arredondados, cards desnecessários, interface carregada, decoração sem função.

Utilizar: sidebar lateral recolhível; navegação por módulos; cabeçalho com notificações e perfil; indicadores objetivos; gráficos interativos; mapas integrados; tabelas com pesquisa, filtros e paginação; modais para ações importantes; toasts de sucesso e erro; estados vazios bem desenhados; layout responsivo. Todos os textos em português brasileiro.

## 3. Arquitetura e tecnologias

Backend Python + Django; Django REST Framework quando necessário; PostgreSQL + PostGIS; frontend em Django Templates ou React/Next.js; mapas com Leaflet ou MapLibre; gráficos com Chart.js, Recharts ou equivalente; processamento geográfico em Python; integração com Copernicus Sentinel-2; queimadas com dados do INPE; armazenamento de documentos preparado para nuvem.

Integrações que dependem de credenciais: camada de serviço pronta para recebê-las. Não inventar APIs, respostas ou integrações. Funcionar localmente, com instruções claras.

## 4. Módulos

### Módulo 01: cadastro e gestão de propriedades
Agricultores; propriedades (nome, responsável, CPF/CNPJ com acesso restrito, município/UF, coordenadas, polígono no mapa, área total, degradada, vegetação existente, destinada à restauração); documentação fundiária e autorizações; fotografias; diagnóstico ambiental; plano de restauração; espécies e mudas planejadas; histórico de atividades.
Tela de detalhes com abas: Visão geral, Mapa, Diagnóstico ambiental, Plano de restauração, Monitoramento, Carbono, Documentos, Investimentos.
Status: Cadastrada, Em análise, Aprovada para participação, Em restauração, Em monitoramento, Suspensa. A aprovação para participação não significa aprovação para certificação de carbono.

### Módulo 02: monitoramento ambiental e prevenção de queimadas
Mapa com todas as propriedades e polígonos; camadas de vegetação e uso do solo; histórico de cobertura vegetal; comparação de períodos; NDVI; histórico de monitoramento; mudanças na vegetação; integração preparada com Sentinel-2 e INPE; focos de calor; alertas de possíveis queimadas; ocorrências; visitas técnicas; upload de fotos e evidências.
Categorias de alerta: atenção ambiental; possível foco de calor; alteração na cobertura vegetal; necessidade de vistoria; ocorrência em acompanhamento; ocorrência resolvida. Cada alerta tem propriedade, localização, data, tipo, fonte, prioridade, descrição, status e histórico de tratamento.
Não apresentar foco de calor como incêndio confirmado. Não apresentar NDVI como medição de carbono. Sem integração configurada, usar dados identificados como DEMONSTRAÇÃO, sem simular consulta real ao satélite.

### Módulo 03: gestão de carbono e mensuração de impacto
Espécies, mudas, data de plantio, área restaurada, inventário de campo, medições (diâmetro e altura), histórico de crescimento, atividades de restauração, estimativas preliminares de CO₂e, consolidação por propriedade e por projeto, relatórios.
Indicadores: hectares em restauração, mudas plantadas, área monitorada, estoque estimado, remoções estimadas, remoções verificadas, créditos emitidos.
Separar obrigatoriamente: ESTIMADO, VERIFICADO, EMITIDO, COMERCIALIZADO. Estimativa nunca aparece como crédito certificado. Metodologia identificada e documentada; não inventar fatores; dados insuficientes → estimativa indisponível ou preliminar.

### Módulo 04: financiamento, investidores e restauração produtiva
Instituições (empresas, bancos, fundações, investidores, apoiadoras) com nome, tipo, responsável, contato, projetos apoiados, total investido e histórico de aportes.
Oportunidades: projetos publicados, propriedades e áreas, objetivo, valor solicitado/captado/pendente, prazo, plano de aplicação, aportes, desembolsos, destinação, prestação de contas, relatórios de impacto. Destinações: mudas, preparo do solo, equipamentos, insumos, assistência técnica, SAF, monitoramento, recuperação de áreas.
Página por projeto e área de transparência financeira para o investidor.
Não implementar captação pública, intermediação financeira regulada nem promessa de retorno: o MVP é ferramenta de gestão e registro de apoios e contratos.

### Módulo 05: certificação e mercado de carbono
Padrão de certificação (Verra VCS, Plan Vivo), elegibilidade, checklist documental, direitos sobre carbono, contratos com agricultores, consentimentos, agrupamento de propriedades, documentação técnica, auditorias, entidades auditoras, validação, verificação, emissão oficial, créditos, vendas e transferências, distribuição de receitas.
Fluxo: 1 cadastrado → 2 elegibilidade em análise → 3 documentação em preparação → 4 submetido para validação → 5 validado → 6 monitoramento → 7 submetido à verificação → 8 verificação aprovada → 9 créditos emitidos no registro → 10 disponíveis para comercialização → 11 comercializados. Cada etapa com data, responsável, documentos e histórico.
Não inventar validações, certificações ou números de registro. Emissão só com evidência documental. O sistema não é certificadora.

## 5. Dashboard principal
Indicadores ambientais, financeiros e de certificação; gráficos de evolução de hectares, investimentos, recursos por finalidade, estimativas de carbono, distribuição geográfica e status de certificação; mapa central. Tudo alimentado pelo banco de dados.

## 6. Perfis de acesso
Administrador (tudo), Agricultor (sua propriedade, documentos, atividades, apoio recebido), Investidor/Instituição (projetos disponíveis, seus aportes, destinação, relatórios), Técnico ambiental (propriedades atribuídas, vistorias, inventários, ocorrências, fotos, relatórios). Cada usuário vê só o permitido.

## 7. Dados demonstrativos
Fictícios, realistas e identificados como DEMONSTRAÇÃO. Municípios de MT (Cuiabá, Chapada dos Guimarães, Poconé, Sinop, Alta Floresta, Cáceres). Mínimo: 5 propriedades, 5 agricultores, 3 instituições, 3 projetos de restauração, 2 com financiamento em andamento, 1 em preparação para certificação, 1 com documentação pendente, monitoramento, plantios, visitas, alertas e histórico de investimentos, todos coerentes.

## 8. Experiência de demonstração
1 entrar como admin → 2 dashboard → 3 propriedade no mapa → 4 diagnóstico → 5 monitoramento → 6 carbono → 7 projeto de restauração → 8 valor necessário → 9 entrar como instituição → 10 registrar aporte → 11 voltar ao admin e ver atualização → 12 etapas da certificação.

## 9. Banco de dados
Usuários, perfis, agricultores, propriedades, polígonos, diagnósticos, planos, espécies, plantios, inventários, monitoramentos, imagens/evidências, alertas, ocorrências, instituições, projetos, financiamentos, aportes, desembolsos, documentos, projetos de carbono, metodologias, auditorias, verificações, emissões, créditos, transações, distribuição de receitas. Histórico das alterações importantes.

## 10. Regras de negócio
1 propriedade participa de projeto; 2 projeto agrupa propriedades quando permitido; 3 propriedade recebe vários aportes; 4 aporte com instituição, valor, data, finalidade e projeto; 5 rastreabilidade; 6 estimativa ≠ crédito; 7 emissão exige comprovação; 8 direitos de carbono em contrato; 9 dados pessoais protegidos; 10 relatórios identificam origem e natureza dos dados; 11 dados demonstrativos identificados; 12 não simular integrações.

## 11. Relatórios em PDF
Perfil da propriedade, diagnóstico, plano de restauração, histórico de monitoramento, inventário, relatório preliminar de carbono, prestação de contas, impacto ambiental, situação documental do projeto de carbono. Com data de emissão, identificação e classificação dos dados (estimado, verificado, emitido).

## 12. Requisitos de qualidade
Código modular, banco funcional, validação, mensagens, permissões no backend, segurança, responsividade, pesquisa/filtros/paginação, upload, exportação, tratamento de erros, persistência, instruções, `.env.example`, migrações, testes.

## 13. Fases
1 planejamento → 2 identidade e interface → 3 funcionalidades → 4 dados e demonstração → 5 testes.

## 14. Entrega final
Sistema funcional, código organizado, migrações, dados e usuários de demonstração, instruções, `.env.example`, documentação da arquitetura, lista de integrações reais e pendentes de credenciais, roteiro de demonstração.

**Prioridade absoluta:** mostrar, de forma visual e funcional, como uma instituição financia a restauração de uma propriedade rural, como o agricultor acompanha esse apoio, como a plataforma monitora os resultados e como os dados se organizam para uma futura certificação de carbono.
