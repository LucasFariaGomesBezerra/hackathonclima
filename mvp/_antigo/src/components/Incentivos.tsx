import { useEffect, useState } from 'react'
import { Banknote, CheckCircle2, Clock, FileSearch, Lock, RotateCcw, ShieldCheck, XCircle } from 'lucide-react'
import { HOJE, analisar, cenarios, classeInfo, contratoTotal, fmtBRL, fmtData, parcelas, projeto, type CenarioId, type Parcela, type StatusParcela } from '../data'
import { carregar, salvar } from '../storage'
import { Aviso, Botao, Card, Kpi, Simulado, Titulo } from './ui'

type Estado = {
  liberadas: number[]
  revisao: number[]
  checklist: Record<number, boolean[]>
  revisor: string
  historico: { quando: string; texto: string }[]
}

const CHAVE = 'restaura:financeiro:v1'
const inicial: Estado = {
  liberadas: [1],
  revisao: [],
  checklist: {},
  revisor: '',
  historico: [
    { quando: '10/11/2025', texto: 'Contrato de R$ 50.000,00 assinado entre financiador e produtor (simulado).' },
    { quando: '20/11/2025', texto: 'Parcela 1 – Implantação inicial: R$ 20.000,00 liberados (simulado).' },
  ],
}

const itensVerificacao = [
  'Vistoria de campo realizada pelo técnico responsável',
  'Fotos georreferenciadas anexadas',
  'Contagem amostral de mudas vivas registrada',
]

const statusInfo: Record<StatusParcela, { rotulo: string; cls: string; Icone: typeof Clock }> = {
  liberada: { rotulo: 'Liberada (simulação)', cls: 'bg-esmeralda text-white', Icone: CheckCircle2 },
  elegivel: { rotulo: 'Apta para análise técnica', cls: 'bg-claro text-floresta', Icone: FileSearch },
  dados_insuficientes: { rotulo: 'Dados insuficientes · revisão', cls: 'bg-cinza text-white', Icone: XCircle },
  revisao: { rotulo: 'Revisão solicitada', cls: 'bg-alerta text-grafite', Icone: RotateCcw },
  aguardando_prazo: { rotulo: 'Aguardando prazo da meta', cls: 'bg-slate-100 text-cinza', Icone: Clock },
  aguardando_anterior: { rotulo: 'Aguardando parcela anterior', cls: 'bg-slate-100 text-cinza', Icone: Lock },
}

function agora() {
  return new Date().toLocaleString('pt-BR', { dateStyle: 'short', timeStyle: 'short' })
}

export default function Incentivos({ cenario }: { cenario: CenarioId }) {
  const [estado, setEstado] = useState<Estado>(() => carregar(CHAVE, inicial))
  useEffect(() => salvar(CHAVE, estado), [estado])

  const analise = analisar(cenarios[cenario].serie)
  const liberado = parcelas.filter((p) => estado.liberadas.includes(p.id)).reduce((s, p) => s + p.valor, 0)
  const saldo = contratoTotal - liberado

  function status(p: Parcela): StatusParcela {
    if (estado.liberadas.includes(p.id)) return 'liberada'
    const anterior = parcelas.find((q) => q.id === p.id - 1)
    if (anterior && !estado.liberadas.includes(anterior.id)) return 'aguardando_anterior'
    if (HOJE < p.abreEm) return 'aguardando_prazo'
    if (estado.revisao.includes(p.id)) return 'revisao'
    if (analise.classe !== 'favoravel') return 'dados_insuficientes'
    return 'elegivel'
  }

  function marcar(id: number, i: number, v: boolean) {
    setEstado((e) => {
      const atual = e.checklist[id] ?? itensVerificacao.map(() => false)
      const novo = [...atual]
      novo[i] = v
      return { ...e, checklist: { ...e.checklist, [id]: novo } }
    })
  }

  function aprovar(p: Parcela) {
    if (estado.liberadas.includes(p.id)) return // bloqueia pagamento duplicado
    const ok = window.confirm(
      `Simular aprovação e liberação da parcela ${p.id} (${fmtBRL(p.valor)})?\n\nNenhum pagamento real será feito.`,
    )
    if (!ok) return
    setEstado((e) => {
      if (e.liberadas.includes(p.id)) return e
      return {
        ...e,
        liberadas: [...e.liberadas, p.id],
        revisao: e.revisao.filter((r) => r !== p.id),
        historico: [
          ...e.historico,
          { quando: agora(), texto: `Verificação técnica concluída por ${e.revisor.trim()} (simulada).` },
          { quando: agora(), texto: `Parcela ${p.id} – ${p.nome}: ${fmtBRL(p.valor)} aprovados e liberados (simulação).` },
        ],
      }
    })
  }

  function solicitarRevisao(p: Parcela) {
    setEstado((e) => ({
      ...e,
      revisao: e.revisao.includes(p.id) ? e.revisao : [...e.revisao, p.id],
      historico: [...e.historico, { quando: agora(), texto: `Revisão solicitada para a parcela ${p.id} – ${p.nome}.` }],
    }))
  }

  function retomar(p: Parcela) {
    setEstado((e) => ({
      ...e,
      revisao: e.revisao.filter((r) => r !== p.id),
      historico: [...e.historico, { quando: agora(), texto: `Parcela ${p.id} voltou para análise após revisão.` }],
    }))
  }

  function reiniciar() {
    if (window.confirm('Restaurar os dados financeiros da demonstração ao estado inicial?')) setEstado(inicial)
  }

  return (
    <div>
      <Titulo icone={<Banknote size={22} />} sub="Como uma empresa financia a restauração em parcelas liberadas conforme metas ambientais verificadas.">
        Incentivos financeiros
      </Titulo>

      <div className="mb-4 flex flex-wrap items-center gap-2 text-sm">
        <Simulado texto="Valores fictícios · nenhum pagamento real" />
        <span className="text-cinza">{projeto.financiador} → {projeto.produtor}</span>
      </div>

      <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
        <Kpi rotulo="Valor contratado" valor={fmtBRL(contratoTotal)} />
        <Kpi rotulo="Valor liberado" valor={fmtBRL(liberado)} detalhe={`${Math.round((liberado / contratoTotal) * 100)}% do contrato`} />
        <Kpi rotulo="Saldo restante" valor={fmtBRL(saldo)} />
        <Kpi rotulo="Situação ambiental" valor={<span className="text-base">{classeInfo[analise.classe].rotulo}</span>} detalhe={cenarios[cenario].nome} />
      </div>

      <div className="mt-3 h-3 w-full overflow-hidden rounded-full bg-slate-200" role="progressbar" aria-valuenow={liberado} aria-valuemin={0} aria-valuemax={contratoTotal} aria-label="Valor liberado">
        <div className="h-full bg-esmeralda transition-all" style={{ width: `${(liberado / contratoTotal) * 100}%` }} />
      </div>

      <h3 className="mb-3 mt-6 font-semibold text-floresta">Linha do tempo das parcelas</h3>
      <ol className="space-y-4">
        {parcelas.map((p) => {
          const st = status(p)
          const { rotulo, cls, Icone } = statusInfo[st]
          const check = estado.checklist[p.id] ?? itensVerificacao.map(() => false)
          const verificacaoOk = check.every(Boolean) && estado.revisor.trim().length >= 3
          return (
            <li key={p.id}>
              <Card className={st === 'elegivel' || st === 'revisao' || st === 'dados_insuficientes' ? 'border-floresta/40 ring-1 ring-floresta/10' : ''}>
                <div className="flex flex-wrap items-start justify-between gap-3">
                  <div>
                    <div className="text-xs font-semibold uppercase tracking-wide text-cinza">Parcela {p.id} · prazo {fmtData(p.prazo)}</div>
                    <div className="mt-0.5 text-lg font-semibold">{p.nome} · {fmtBRL(p.valor)}</div>
                  </div>
                  <span className={`inline-flex items-center gap-1 rounded-full px-2.5 py-1 text-xs font-semibold ${cls}`}>
                    <Icone size={14} aria-hidden /> {rotulo}
                  </span>
                </div>
                <div className="mt-3 grid gap-3 text-sm md:grid-cols-2">
                  <div>
                    <div className="text-xs font-medium text-cinza">Meta ambiental</div>
                    <p>{p.meta}</p>
                  </div>
                  <div>
                    <div className="text-xs font-medium text-cinza">Evidências</div>
                    <ul>
                      {p.evidencias.map((ev) => (
                        <li key={ev}>• {ev}</li>
                      ))}
                      {p.id === 2 && (
                        <li>
                          • Análise remota:{' '}
                          <span className="font-medium">{classeInfo[analise.classe].rotulo}</span>
                        </li>
                      )}
                    </ul>
                  </div>
                </div>

                {st === 'dados_insuficientes' && (
                  <div className="mt-4">
                    <Aviso tom="atencao">
                      A análise remota não sustenta a meta ({classeInfo[analise.classe].rotulo.toLowerCase()}). A parcela <b>não é reprovada
                      automaticamente</b>: segue para revisão com nova imagem ou vistoria de campo. A aprovação fica bloqueada até lá.
                    </Aviso>
                  </div>
                )}

                {st === 'revisao' && (
                  <div className="mt-4 flex flex-wrap items-center gap-3">
                    <span className="text-sm text-cinza">Aguardando complemento de evidências.</span>
                    <Botao variante="secundario" onClick={() => retomar(p)}>Retomar análise</Botao>
                  </div>
                )}

                {st === 'elegivel' && (
                  <div className="mt-4 rounded-lg border border-slate-200 bg-natural p-4">
                    <div className="flex items-center gap-2 text-sm font-semibold text-floresta">
                      <ShieldCheck size={16} /> Verificação técnica (demonstrativa)
                    </div>
                    <p className="mt-1 text-xs text-cinza">
                      O satélite indica tendência favorável, mas <b>o NDVI sozinho não aprova pagamento</b>. Um técnico precisa confirmar em campo.
                    </p>
                    <div className="mt-3 space-y-2">
                      {itensVerificacao.map((item, i) => (
                        <label key={item} className="flex items-start gap-2 text-sm">
                          <input type="checkbox" checked={check[i]} onChange={(e) => marcar(p.id, i, e.target.checked)} className="mt-0.5 h-4 w-4 accent-floresta" />
                          {item}
                        </label>
                      ))}
                      <label className="block text-sm">
                        <span className="block text-xs font-medium text-cinza">Responsável pela verificação</span>
                        <input
                          value={estado.revisor}
                          onChange={(e) => setEstado((s) => ({ ...s, revisor: e.target.value }))}
                          placeholder="Ex.: Técnica responsável (fictícia)"
                          className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-esmeralda focus:outline-none focus:ring-1 focus:ring-esmeralda sm:max-w-sm"
                        />
                      </label>
                    </div>
                    <div className="mt-4 flex flex-wrap gap-2">
                      <Botao onClick={() => aprovar(p)} disabled={!verificacaoOk}>
                        <CheckCircle2 size={16} /> Aprovar e simular liberação
                      </Botao>
                      <Botao variante="secundario" onClick={() => solicitarRevisao(p)}>
                        <RotateCcw size={16} /> Solicitar revisão
                      </Botao>
                    </div>
                    {!verificacaoOk && <p className="mt-2 text-xs text-cinza">Marque todos os itens e informe o responsável para habilitar a aprovação.</p>}
                  </div>
                )}
              </Card>
            </li>
          )
        })}
      </ol>

      <Card className="mt-6">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h3 className="font-semibold text-floresta">Histórico financeiro</h3>
          <Botao variante="secundario" onClick={reiniciar}>
            <RotateCcw size={16} /> Restaurar demonstração
          </Botao>
        </div>
        <ol className="mt-3 space-y-2 border-l-2 border-claro pl-4 text-sm">
          {[...estado.historico].reverse().map((h, i) => (
            <li key={i}>
              <span className="text-xs text-cinza">{h.quando}</span>
              <div>{h.texto}</div>
            </li>
          ))}
        </ol>
      </Card>

      <div className="mt-5">
        <Aviso>
          O desembolso depende de <b>revisão humana</b>, das condições do contrato e da avaliação técnica, nunca apenas do satélite ou de uma
          análise automática. Eventos climáticos (seca extrema, fogo) levam a replanejamento das metas, sem punição automática ao produtor.
        </Aviso>
      </div>
    </div>
  )
}
