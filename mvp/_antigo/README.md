# Restaura+ · MVP de validação

Demonstração interativa para o Hackathon de Clima Cuiabá 2026 (Desafio 03 – Finanças verdes).
Prompt de origem: [../prompts/mvp/restaura-plus-mvp.md](../prompts/mvp/restaura-plus-mvp.md).

## Como rodar

```bash
cd mvp
npm install
npm run dev        # http://localhost:5173 (abre também na rede local, para testar no celular)
```

Versão de produção: `npm run build` gera a pasta `dist/`. Para servi-la: `npm run preview`.

## Telas

| # | Seção | O que demonstra |
|---|---|---|
| 1 | Apresentação | Problema, proposta de valor, como funciona, benefícios, modelo B2B2C, crédito de carbono |
| 2 | Área | Projeto fictício em Colniza-MT, mapa com polígono e comparação antes/depois (simulada) |
| 3 | Monitoramento | NDVI inicial/atual, gráfico, tendência, alertas, recomendações, qualidade dos dados; 2 cenários |
| 4 | Incentivos | R$ 50 mil em 4 parcelas; aprovação simulada só após verificação técnica humana |
| 5 | Validação | Formulário de entrevista, painel de respostas e exportação CSV |

## Roteiro de demonstração (~3 min)
1. **Apresentação:** problema e frase central.
2. **Área:** mapa, polígono e arraste do comparador antes/depois.
3. **Monitoramento:** NDVI de 0,24 para 0,59, regras e limites do indicador.
   Troque para o **Cenário B** e mostre que o sistema marca "dados insuficientes".
4. **Incentivos:** no Cenário B, a parcela 2 fica bloqueada. Volte ao Cenário A e preencha a verificação técnica.
   Aprove a parcela e mostre o saldo e o histórico atualizados.
   Clique em **Restaurar demonstração** para zerar.
5. **Validação:** registre a resposta do entrevistado na hora.

## O que é real, simulado e futuro

| Real | Simulado / fictício | Futuro (fora do MVP) |
|---|---|---|
| Cálculos e regras de classificação | Projeto, pessoas, empresa e polígono | Imagens Sentinel-2 reais (Copernicus) e cálculo NDVI B8/B4 |
| Mapa-base (Esri/OSM, data indefinida, não analisado) | Séries de NDVI e imagens antes/depois | Modelo de IA treinado |
| Formulário e painel de validação (respostas reais) | Contrato, parcelas e liberações | Agregação de propriedades, contratos reais, integração bancária |
| Dado de 76% do Fundo Clima (material oficial do evento) | Verificação técnica | Avaliação de carbono por metodologia certificada |

## Observações
- As respostas de validação e o estado financeiro ficam no **localStorage**, ou seja, só no navegador onde foram registrados.
  Exporte o CSV de cada aparelho antes de limpar o navegador.
- O mapa precisa de internet. O resto funciona offline depois de carregado.
- Nenhum pagamento real é feito. Nenhum crédito de carbono é emitido. A análise usa regras, não IA.
