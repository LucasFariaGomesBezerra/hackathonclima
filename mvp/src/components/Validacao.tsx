import { useEffect, useState, type FormEvent, type ReactNode } from 'react'
import { ClipboardCheck, Download, Trash2 } from 'lucide-react'
import { baixarArquivo, carregar, salvar } from '../storage'
import { Aviso, Botao, Card, Kpi, Titulo } from './ui'

const perfis = ['Produtor rural', 'Empresa financiadora', 'Cooperativa', 'Especialista ambiental', 'Investidor'] as const
const funcionalidades = [
  'Mapa e comparação temporal',
  'Monitoramento NDVI e alertas',
  'Pagamento progressivo por metas',
  'Transparência para o financiador',
  'Agrupamento de pequenas propriedades',
  'Outra',
]
const pagadores = ['Empresa financiadora', 'Cooperativa / associação', 'Produtor rural', 'Governo / programa público', 'Fundo ou investidor', 'Não sei']
const relacoes = ['Nenhuma', 'Mentor do hackathon', 'Amigo ou familiar', 'Outro participante']

export type Resposta = {
  id: string
  registradoEm: string
  entrevistador: string
  relacao: string
  perfil: string
  q1Dificuldade: string
  q2ComoResolve: string
  q3Funcionalidade: string
  q4OQueFalta: string
  q5Piloto: string
  q6Contrataria: string
  q7QuemPaga: string
  q8Condicoes: string
  nome: string
  contato: string
  organizacao: string
  autorizaContato: boolean
}

const CHAVE = 'restaura:validacao:v1'
const vazio: Omit<Resposta, 'id' | 'registradoEm'> = {
  entrevistador: '',
  relacao: 'Nenhuma',
  perfil: '',
  q1Dificuldade: '',
  q2ComoResolve: '',
  q3Funcionalidade: '',
  q4OQueFalta: '',
  q5Piloto: '',
  q6Contrataria: '',
  q7QuemPaga: '',
  q8Condicoes: '',
  nome: '',
  contato: '',
  organizacao: '',
  autorizaContato: false,
}

const hipoteses = [
  'Produtores enfrentam dificuldades para financiar a restauração ambiental.',
  'Empresas precisam de maior transparência sobre os resultados dos projetos financiados.',
  'O monitoramento por satélite pode reduzir os custos de acompanhamento.',
  'Produtores aceitariam incentivos progressivos vinculados a metas ambientais.',
  'Empresas contratariam uma solução de monitoramento e gestão desses investimentos.',
  'Agrupar pequenos projetos facilitaria o acesso ao financiamento e ao carbono.',
]

function Pergunta({ n, titulo, children }: { n: number; titulo: string; children: ReactNode }) {
  return (
    <fieldset className="space-y-2">
      <legend className="text-sm font-medium">
        <span className="mr-1 text-esmeralda">{n}.</span> {titulo}
      </legend>
      {children}
    </fieldset>
  )
}

function Opcoes({ nome, valores, valor, onChange }: { nome: string; valores: string[]; valor: string; onChange: (v: string) => void }) {
  return (
    <div className="flex flex-wrap gap-2">
      {valores.map((v) => (
        <label
          key={v}
          className={`cursor-pointer rounded-lg border px-3 py-1.5 text-sm has-[:focus-visible]:ring-2 has-[:focus-visible]:ring-esmeralda ${valor === v ? 'border-floresta bg-floresta text-white' : 'border-slate-300 bg-white hover:border-floresta'}`}
        >
          <input type="radio" name={nome} value={v} checked={valor === v} onChange={() => onChange(v)} className="sr-only" />
          {v}
        </label>
      ))}
    </div>
  )
}

const campo = 'w-full rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-esmeralda focus:outline-none focus:ring-1 focus:ring-esmeralda'

function contar(rs: Resposta[], k: keyof Resposta, v: string) {
  return rs.filter((r) => r[k] === v).length
}

export default function Validacao() {
  const [respostas, setRespostas] = useState<Resposta[]>(() => carregar(CHAVE, [] as Resposta[]))
  const [form, setForm] = useState(vazio)
  const [msg, setMsg] = useState('')
  useEffect(() => salvar(CHAVE, respostas), [respostas])

  const set = <K extends keyof typeof vazio>(k: K, v: (typeof vazio)[K]) => setForm((f) => ({ ...f, [k]: v }))

  const temContato = form.nome.trim() !== '' || form.contato.trim() !== ''
  const valido = form.perfil !== '' && form.q1Dificuldade !== '' && form.q5Piloto !== '' && (!temContato || form.autorizaContato)

  function enviar(e: FormEvent) {
    e.preventDefault()
    if (!valido) return
    const r: Resposta = { ...form, id: crypto.randomUUID(), registradoEm: new Date().toISOString() }
    if (!r.autorizaContato) {
      r.nome = ''
      r.contato = ''
    }
    setRespostas((rs) => [...rs, r])
    setForm({ ...vazio, entrevistador: form.entrevistador })
    setMsg('Resposta registrada. Obrigado!')
    window.scrollTo({ top: 0, behavior: 'smooth' })
    setTimeout(() => setMsg(''), 4000)
  }

  function exportarCsv() {
    if (respostas.length === 0) return
    const cols = Object.keys(respostas[0]) as (keyof Resposta)[]
    const esc = (v: unknown) => `"${String(v ?? '').replace(/"/g, '""')}"`
    const csv = [cols.join(';'), ...respostas.map((r) => cols.map((c) => esc(r[c])).join(';'))].join('\n')
    baixarArquivo(`restaura-validacao-${new Date().toISOString().slice(0, 10)}.csv`, '﻿' + csv, 'text/csv;charset=utf-8')
  }

  function limpar() {
    if (window.confirm(`Apagar as ${respostas.length} respostas deste navegador? Exporte o CSV antes.`)) setRespostas([])
  }

  const total = respostas.length
  const dificuldade = contar(respostas, 'q1Dificuldade', 'Sim') + contar(respostas, 'q1Dificuldade', 'Em parte')
  const pilotoSim = contar(respostas, 'q5Piloto', 'Sim')
  const pilotoTalvez = contar(respostas, 'q5Piloto', 'Talvez')
  const contratariaSim = contar(respostas, 'q6Contrataria', 'Sim')
  const contatos = respostas.filter((r) => r.autorizaContato).length
  const isentas = respostas.filter((r) => r.relacao === 'Nenhuma').length

  return (
    <div>
      <Titulo icone={<ClipboardCheck size={22} />} sub="Registre aqui as conversas com produtores, empresas, cooperativas, especialistas e investidores.">
        Validação da proposta
      </Titulo>

      {msg && <div className="mb-4 rounded-lg bg-esmeralda px-4 py-3 text-sm font-semibold text-white" role="status">{msg}</div>}

      {/* Painel */}
      <Card className="mb-5">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h3 className="font-semibold text-floresta">Painel de evidências (respostas reais registradas neste dispositivo)</h3>
          <div className="flex flex-wrap gap-2">
            <Botao variante="secundario" onClick={exportarCsv} disabled={total === 0}><Download size={16} /> Exportar CSV</Botao>
            <Botao variante="perigo" onClick={limpar} disabled={total === 0}><Trash2 size={16} /> Apagar</Botao>
          </div>
        </div>
        {total === 0 ? (
          <p className="mt-3 text-sm text-cinza">Nenhuma resposta registrada ainda. Os números aparecem aqui conforme as entrevistas forem feitas.</p>
        ) : (
          <>
            <div className="mt-4 grid grid-cols-2 gap-3 lg:grid-cols-5">
              <Kpi rotulo="Respostas" valor={total} detalhe={`${isentas} sem relação com a equipe`} />
              <Kpi rotulo="Relatam dificuldade" valor={`${dificuldade}/${total}`} detalhe="Sim ou em parte" />
              <Kpi rotulo="Participariam do piloto" valor={`${pilotoSim}/${total}`} detalhe={`+ ${pilotoTalvez} talvez`} />
              <Kpi rotulo="Contratariam" valor={`${contratariaSim}/${total}`} detalhe="Responderam sim" />
              <Kpi rotulo="Autorizaram contato" valor={contatos} detalhe="Compromisso de continuidade" />
            </div>
            <div className="mt-4 grid gap-4 text-sm md:grid-cols-2">
              <div>
                <div className="text-xs font-semibold uppercase tracking-wide text-cinza">Por perfil</div>
                <ul className="mt-1">
                  {perfis.map((p) => (
                    <li key={p} className="flex justify-between border-b border-slate-100 py-1"><span>{p}</span><b>{contar(respostas, 'perfil', p)}</b></li>
                  ))}
                </ul>
              </div>
              <div>
                <div className="text-xs font-semibold uppercase tracking-wide text-cinza">Quem deveria pagar</div>
                <ul className="mt-1">
                  {pagadores.map((p) => (
                    <li key={p} className="flex justify-between border-b border-slate-100 py-1"><span>{p}</span><b>{contar(respostas, 'q7QuemPaga', p)}</b></li>
                  ))}
                </ul>
              </div>
            </div>
          </>
        )}
        <p className="mt-3 text-xs text-cinza">
          As respostas ficam salvas apenas neste navegador. Se a equipe usar vários aparelhos, exporte o CSV de cada um e junte numa planilha.
        </p>
      </Card>

      <div className="grid gap-5 lg:grid-cols-3">
        <Card className="lg:col-span-2">
          <form onSubmit={enviar} className="space-y-6">
            <div className="grid gap-3 sm:grid-cols-2">
              <label className="text-sm">
                <span className="block text-xs font-medium text-cinza">Entrevistador (da equipe)</span>
                <input className={campo} value={form.entrevistador} onChange={(e) => set('entrevistador', e.target.value)} />
              </label>
              <label className="text-sm">
                <span className="block text-xs font-medium text-cinza">Relação do entrevistado com a equipe</span>
                <select className={campo} value={form.relacao} onChange={(e) => set('relacao', e.target.value)}>
                  {relacoes.map((r) => <option key={r}>{r}</option>)}
                </select>
              </label>
            </div>

            <Pergunta n={0} titulo="Perfil do entrevistado *">
              <Opcoes nome="perfil" valores={[...perfis]} valor={form.perfil} onChange={(v) => set('perfil', v)} />
            </Pergunta>

            <Pergunta n={1} titulo="Você já enfrentou dificuldades relacionadas ao financiamento ou monitoramento da restauração ambiental? *">
              <Opcoes nome="q1" valores={['Sim', 'Em parte', 'Não']} valor={form.q1Dificuldade} onChange={(v) => set('q1Dificuldade', v)} />
            </Pergunta>

            <Pergunta n={2} titulo="Como resolve esse problema atualmente?">
              <textarea rows={2} className={campo} value={form.q2ComoResolve} onChange={(e) => set('q2ComoResolve', e.target.value)} />
            </Pergunta>

            <Pergunta n={3} titulo="Qual funcionalidade apresentada seria mais útil?">
              <Opcoes nome="q3" valores={funcionalidades} valor={form.q3Funcionalidade} onChange={(v) => set('q3Funcionalidade', v)} />
            </Pergunta>

            <Pergunta n={4} titulo="O que falta nesta solução?">
              <textarea rows={2} className={campo} value={form.q4OQueFalta} onChange={(e) => set('q4OQueFalta', e.target.value)} />
            </Pergunta>

            <Pergunta n={5} titulo="Você participaria de um projeto-piloto? *">
              <Opcoes nome="q5" valores={['Sim', 'Talvez', 'Não']} valor={form.q5Piloto} onChange={(v) => set('q5Piloto', v)} />
            </Pergunta>

            <Pergunta n={6} titulo="Você ou sua instituição contrataria uma solução semelhante?">
              <Opcoes nome="q6" valores={['Sim', 'Talvez', 'Não', 'Não se aplica']} valor={form.q6Contrataria} onChange={(v) => set('q6Contrataria', v)} />
            </Pergunta>

            <Pergunta n={7} titulo="Quem deveria pagar pelo serviço?">
              <Opcoes nome="q7" valores={pagadores} valor={form.q7QuemPaga} onChange={(v) => set('q7QuemPaga', v)} />
            </Pergunta>

            <Pergunta n={8} titulo="Quais condições seriam necessárias para contratar a solução?">
              <textarea rows={2} className={campo} value={form.q8Condicoes} onChange={(e) => set('q8Condicoes', e.target.value)} />
            </Pergunta>

            <fieldset className="space-y-3 rounded-lg border border-slate-200 p-4">
              <legend className="px-1 text-sm font-medium">Contato (opcional)</legend>
              <div className="grid gap-3 sm:grid-cols-3">
                <input className={campo} placeholder="Nome" value={form.nome} onChange={(e) => set('nome', e.target.value)} aria-label="Nome" />
                <input className={campo} placeholder="E-mail ou telefone" value={form.contato} onChange={(e) => set('contato', e.target.value)} aria-label="E-mail ou telefone" />
                <input className={campo} placeholder="Organização" value={form.organizacao} onChange={(e) => set('organizacao', e.target.value)} aria-label="Organização" />
              </div>
              <label className="flex items-start gap-2 text-sm">
                <input type="checkbox" checked={form.autorizaContato} onChange={(e) => set('autorizaContato', e.target.checked)} className="mt-0.5 h-4 w-4 accent-floresta" />
                Autorizo a equipe Restaura+ a entrar em contato para um projeto-piloto ou nova conversa.
              </label>
              {temContato && !form.autorizaContato && <p className="text-xs text-perigo">Para guardar nome ou contato, é preciso marcar a autorização.</p>}
            </fieldset>

            <div className="flex items-center gap-3">
              <Botao type="submit" disabled={!valido}>Registrar resposta</Botao>
              <span className="text-xs text-cinza">* obrigatórias</span>
            </div>
          </form>
        </Card>

        <div className="space-y-5">
          <Card>
            <h3 className="font-semibold text-floresta">Hipóteses que estamos testando</h3>
            <p className="mt-1 text-xs text-cinza">Ainda não comprovadas. As respostas servem para confirmar ou derrubar cada uma.</p>
            <ol className="mt-3 list-decimal space-y-2 pl-5 text-sm">
              {hipoteses.map((h) => <li key={h}>{h}</li>)}
            </ol>
          </Card>
          <Aviso>
            <b>Boas práticas:</b> pergunte sobre experiências reais antes de mostrar a solução; elogio não é evidência; registre também as respostas
            negativas. Conversas com amigos, familiares ou mentores ficam marcadas e não contam como evidência de cliente.
          </Aviso>
        </div>
      </div>
    </div>
  )
}
