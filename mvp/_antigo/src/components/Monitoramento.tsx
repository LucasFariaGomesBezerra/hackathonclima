import { Activity, AlertTriangle, ArrowRight, Info, Lightbulb } from 'lucide-react'
import { CartesianGrid, Line, LineChart, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { analisar, cenarios, classeInfo, fmtMes, fmtNum, regras, type CenarioId } from '../data'
import { Aviso, Botao, Card, Kpi, Simulado, Titulo } from './ui'

export default function Monitoramento({
  cenario,
  setCenario,
  irPara,
}: {
  cenario: CenarioId
  setCenario: (c: CenarioId) => void
  irPara: (aba: string) => void
}) {
  const serie = cenarios[cenario].serie
  const a = analisar(serie)
  const dados = serie.map((o) => ({
    mes: fmtMes(o.data),
    ndvi: o.ndvi !== null && o.pixelsValidos >= regras.minPixelsValidos ? o.ndvi : null,
    pixels: o.pixelsValidos,
    nota: o.nota,
  }))

  return (
    <div>
      <Titulo icone={<Activity size={22} />} sub="Índice de vegetação (NDVI) da área ao longo de 12 meses, com análise por regras transparentes.">
        Monitoramento inteligente
      </Titulo>

      <div className="mb-5 flex flex-wrap items-center gap-2" role="group" aria-label="Cenário de demonstração">
        {(Object.keys(cenarios) as CenarioId[]).map((c) => (
          <button
            key={c}
            onClick={() => setCenario(c)}
            aria-pressed={cenario === c}
            className={`rounded-lg border px-3 py-1.5 text-sm font-medium ${cenario === c ? 'border-floresta bg-floresta text-white' : 'border-slate-200 bg-white text-cinza hover:text-floresta'}`}
          >
            {cenarios[c].nome}
          </button>
        ))}
        <Simulado texto="Séries sintéticas" />
      </div>

      <div className="grid grid-cols-2 gap-3 md:grid-cols-3 lg:grid-cols-5">
        <Kpi rotulo="NDVI inicial" valor={fmtNum(a.inicial)} detalhe="1ª observação válida" />
        <Kpi rotulo="NDVI atual" valor={fmtNum(a.atual)} detalhe="Última observação válida" />
        <Kpi rotulo="Variação" valor={a.variacao === null ? '—' : `${a.variacao >= 0 ? '+' : ''}${fmtNum(a.variacao)}`} detalhe="Atual − inicial" />
        <Kpi rotulo="Observações válidas" valor={`${a.validas}/${a.total}`} detalhe={`Mínimo exigido: ${regras.minObsValidas}`} />
        <Kpi rotulo="Qualidade dos dados" valor={`${a.qualidade}%`} detalhe="Média de pixels sem nuvem" />
      </div>

      <div className="mt-5 grid gap-5 lg:grid-cols-3">
        <Card className="lg:col-span-2">
          <h3 className="mb-3 font-semibold text-floresta">Evolução do NDVI</h3>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={dados} margin={{ top: 5, right: 10, left: -20, bottom: 0 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="mes" tick={{ fontSize: 11, fill: '#64748B' }} />
                <YAxis domain={[0, 0.8]} tick={{ fontSize: 11, fill: '#64748B' }} tickFormatter={(v) => String(v).replace('.', ',')} />
                <Tooltip
                  formatter={(v: number) => [fmtNum(v), 'NDVI']}
                  labelFormatter={(l, p) => {
                    const d = p?.[0]?.payload
                    return d ? `${l} · ${d.pixels}% pixels válidos${d.nota ? ` · ${d.nota}` : ''}` : l
                  }}
                />
                {a.inicial !== null && <ReferenceLine y={a.inicial} stroke="#94a3b8" strokeDasharray="4 4" label={{ value: 'inicial', fontSize: 10, fill: '#64748B', position: 'insideTopLeft' }} />}
                <Line type="monotone" dataKey="ndvi" stroke="#174C3C" strokeWidth={2.5} dot={{ r: 3, fill: '#24A36D' }} connectNulls={false} isAnimationActive={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>
          <p className="mt-2 text-xs text-cinza">
            Meses sem ponto: observação descartada por nuvem, sombra ou fumaça (menos de {regras.minPixelsValidos}% de pixels válidos).
          </p>
        </Card>

        <Card>
          <h3 className="font-semibold text-floresta">Tendência de recuperação</h3>
          <div className={`mt-3 rounded-lg px-3 py-2 text-sm font-semibold ${classeInfo[a.classe].cor}`}>{classeInfo[a.classe].rotulo}</div>
          <p className="mt-3 text-sm text-grafite">
            {a.classe === 'favoravel' &&
              'O índice apresentou tendência favorável em observações comparáveis. É necessária avaliação complementar em campo para confirmar a recuperação da vegetação nativa.'}
            {a.classe === 'insuficiente' &&
              'Não há observações válidas suficientes para avaliar a meta. O sistema não recomenda aprovação: é preciso nova imagem ou vistoria de campo.'}
            {a.classe === 'acompanhamento' && 'O índice cresceu pouco no período. Recomenda-se acompanhamento mais próximo.'}
            {a.classe === 'problema' && 'O índice caiu no período. Recomenda-se inspeção de campo.'}
          </p>
          <details className="mt-4 text-xs text-cinza">
            <summary className="cursor-pointer font-medium text-floresta">Como a classificação é feita (regras)</summary>
            <ul className="mt-2 space-y-1">
              <li>• Observação conta se tiver ≥ {regras.minPixelsValidos}% de pixels válidos.</li>
              <li>• Menos de {regras.minObsValidas} observações válidas → dados insuficientes.</li>
              <li>• Variação ≥ +{fmtNum(regras.ganhoFavoravel)} e inclinação positiva → tendência favorável.</li>
              <li>• Variação entre 0 e +{fmtNum(regras.ganhoFavoravel)} → acompanhamento.</li>
              <li>• Variação negativa → possível problema.</li>
              <li>• Queda ≥ {fmtNum(regras.quedaAlerta)} entre observações → alerta.</li>
              <li>Inclinação calculada: {a.inclinacao === null ? '—' : `${fmtNum(a.inclinacao, 3)} por mês`}.</li>
            </ul>
            <p className="mt-2">Limiares definidos para esta demonstração. Num projeto real, cada contrato define os seus, conforme bioma e método.</p>
          </details>
        </Card>
      </div>

      <div className="mt-5 grid gap-5 lg:grid-cols-2">
        <Card>
          <h3 className="flex items-center gap-2 font-semibold text-floresta"><AlertTriangle size={18} /> Alertas</h3>
          {a.alertas.length === 0 ? (
            <p className="mt-2 text-sm text-cinza">Nenhum alerta no período.</p>
          ) : (
            <ul className="mt-3 space-y-2 text-sm">
              {a.alertas.map((al, i) => (
                <li key={i} className="flex gap-2">
                  {al.tipo === 'atencao' ? <AlertTriangle size={16} className="mt-0.5 shrink-0 text-alerta" aria-label="Atenção" /> : <Info size={16} className="mt-0.5 shrink-0 text-cinza" aria-label="Informação" />}
                  <span>{al.texto}</span>
                </li>
              ))}
            </ul>
          )}
        </Card>
        <Card>
          <h3 className="flex items-center gap-2 font-semibold text-floresta"><Lightbulb size={18} /> Recomendações</h3>
          <ul className="mt-3 space-y-2 text-sm">
            {a.recomendacoes.map((r) => (
              <li key={r}>• {r}</li>
            ))}
          </ul>
        </Card>
      </div>

      <div className="mt-5 space-y-3">
        <Aviso tom="atencao">
          <b>Limites do indicador:</b> o crescimento do NDVI mede a resposta da vegetação à luz. Sozinho, ele <b>não comprova</b> a recuperação de
          vegetação nativa, a sobrevivência das mudas, a biodiversidade nem a geração de créditos de carbono. Áreas pequenas e estreitas e
          variações sazonais (seca) também afetam o índice.
        </Aviso>
        <Aviso>
          <b>Análise por regras, não por IA:</b> este MVP ainda não tem um modelo de inteligência artificial treinado. A classificação usa regras
          simples e visíveis acima. A estrutura está pronta para receber um modelo no futuro.
        </Aviso>
      </div>

      <div className="mt-5">
        <Botao onClick={() => irPara('incentivos')}>Ver incentivos financeiros <ArrowRight size={16} /></Botao>
      </div>
    </div>
  )
}
