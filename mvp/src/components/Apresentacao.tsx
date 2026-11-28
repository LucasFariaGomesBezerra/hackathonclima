import { ArrowRight, Banknote, Building2, CheckCircle2, Leaf, Satellite, ShieldCheck, Sprout, Users } from 'lucide-react'
import { Botao, Card } from './ui'

const passos = [
  { icone: Banknote, titulo: 'Financiar', texto: 'A empresa financia a implantação da restauração desde o início.' },
  { icone: Satellite, titulo: 'Monitorar', texto: 'Imagens de satélite acompanham a evolução da vegetação na mesma área.' },
  { icone: ShieldCheck, titulo: 'Verificar', texto: 'Um técnico confirma em campo o que o satélite indica.' },
  { icone: Sprout, titulo: 'Recompensar', texto: 'Novas parcelas são liberadas conforme as metas ambientais são cumpridas.' },
]

export default function Apresentacao({ irPara }: { irPara: (aba: string) => void }) {
  return (
    <div className="space-y-8">
      {/* Hero */}
      <section className="rounded-2xl bg-floresta px-6 py-10 text-white sm:px-10">
        <p className="text-sm font-medium uppercase tracking-wider text-claro">Hackathon de Clima · Cuiabá · Desafio 03 – Finanças verdes</p>
        <h1 className="mt-3 max-w-3xl text-3xl font-bold leading-tight sm:text-4xl">
          Não recompensamos apenas quem planta. Recompensamos quem recupera a natureza e garante sua continuidade.
        </h1>
        <p className="mt-4 max-w-2xl text-claro">
          O Restaura+ conecta pequenos e médios produtores de Mato Grosso a empresas que querem financiar a restauração, com
          monitoramento por satélite e liberação de recursos por metas verificadas.
        </p>
        <div className="mt-6 flex flex-wrap gap-3">
          <button
            onClick={() => irPara('area')}
            className="inline-flex items-center gap-2 rounded-lg bg-white px-4 py-2.5 text-sm font-semibold text-floresta hover:bg-claro focus:outline-none focus-visible:ring-2 focus-visible:ring-white"
          >
            Conhecer demonstração <ArrowRight size={16} />
          </button>
          <button
            onClick={() => irPara('validacao')}
            className="inline-flex items-center gap-2 rounded-lg border border-white/60 px-4 py-2.5 text-sm font-semibold text-white hover:bg-white/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-white"
          >
            Tenho interesse em participar
          </button>
        </div>
      </section>

      {/* Problema */}
      <section className="grid gap-4 md:grid-cols-2">
        <Card>
          <h3 className="font-semibold text-floresta">O problema</h3>
          <ul className="mt-3 space-y-2 text-sm text-grafite">
            <li>• O custo de restaurar é <b>imediato</b>; o retorno financeiro pode levar <b>anos</b>.</li>
            <li>• O pequeno e médio produtor não consegue financiar a recuperação de áreas degradadas.</li>
            <li>• Quem financia precisa de <b>evidência confiável</b> de que a área está se recuperando.</li>
            <li>• O crédito de carbono tem barreiras de entrada, custo de certificação e retorno longo.</li>
          </ul>
        </Card>
        <Card className="flex flex-col justify-center">
          <div className="text-4xl font-bold text-floresta">76%</div>
          <p className="mt-1 text-sm text-grafite">
            dos R$ 27,5 bilhões do Fundo Clima para empréstimos em 2026 ainda estavam sem aprovação em agosto.
          </p>
          <p className="mt-2 text-xs text-cinza">Fonte: BNDES e Instituto Talanoa, ago/2026 (material oficial do hackathon).</p>
          <p className="mt-3 text-sm font-medium text-floresta">O recurso existe. Falta transformar restauração em projeto acompanhável e financiável.</p>
        </Card>
      </section>

      {/* Como funciona */}
      <section>
        <h3 className="mb-3 text-lg font-semibold text-floresta">Como funciona</h3>
        <ol className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          {passos.map((p, i) => (
            <li key={p.titulo} className="rounded-xl border border-slate-200 bg-white p-4">
              <div className="flex items-center gap-2 text-floresta">
                <span className="flex h-7 w-7 items-center justify-center rounded-full bg-claro text-sm font-bold">{i + 1}</span>
                <p.icone size={18} aria-hidden />
                <span className="font-semibold">{p.titulo}</span>
              </div>
              <p className="mt-2 text-sm text-cinza">{p.texto}</p>
            </li>
          ))}
        </ol>
      </section>

      {/* Benefícios */}
      <section className="grid gap-4 md:grid-cols-2">
        <Card>
          <h3 className="flex items-center gap-2 font-semibold text-floresta"><Leaf size={18} /> Para o produtor</h3>
          <ul className="mt-3 space-y-2 text-sm">
            {['Recurso inicial para começar a restauração', 'Incentivos ao longo da recuperação, não só no plantio', 'Alertas preventivos sobre possíveis problemas na área', 'Evidências organizadas sem burocracia extra'].map((t) => (
              <li key={t} className="flex gap-2"><CheckCircle2 size={16} className="mt-0.5 shrink-0 text-esmeralda" />{t}</li>
            ))}
          </ul>
        </Card>
        <Card>
          <h3 className="flex items-center gap-2 font-semibold text-floresta"><Building2 size={18} /> Para a empresa financiadora</h3>
          <ul className="mt-3 space-y-2 text-sm">
            {['Transparência sobre o resultado de cada real investido', 'Pagamento por metas: menor risco de recurso sem resultado', 'Acompanhamento remoto com menor custo de visitas', 'Carteira de pequenos projetos agrupados (evolução futura)'].map((t) => (
              <li key={t} className="flex gap-2"><CheckCircle2 size={16} className="mt-0.5 shrink-0 text-esmeralda" />{t}</li>
            ))}
          </ul>
        </Card>
      </section>

      {/* Modelo de negócio + carbono */}
      <section className="grid gap-4 lg:grid-cols-2">
        <Card>
          <h3 className="flex items-center gap-2 font-semibold text-floresta"><Users size={18} /> Modelo de negócio (hipótese B2B2C)</h3>
          <p className="mt-2 text-sm text-grafite">
            Empresas financiadoras e cooperativas <b>contratam</b> a plataforma; produtores rurais <b>usam</b> seus serviços sem custo direto.
          </p>
          <p className="mt-3 text-xs font-semibold uppercase tracking-wide text-cinza">Possíveis fontes de receita</p>
          <ul className="mt-1 grid grid-cols-1 gap-1 text-sm sm:grid-cols-2">
            {['Assinatura empresarial', 'Cobrança por hectare monitorado', 'Taxa de gestão de projetos', 'Licenciamento para cooperativas', 'Relatórios e monitoramento adicionais'].map((t) => (
              <li key={t}>• {t}</li>
            ))}
          </ul>
          <p className="mt-3 text-xs text-cinza">Preços ainda não definidos: dependem da validação com potenciais clientes.</p>
        </Card>
        <Card>
          <h3 className="font-semibold text-floresta">E o crédito de carbono?</h3>
          <p className="mt-2 text-sm text-grafite">É uma <b>possibilidade futura</b>, não receita garantida. São coisas diferentes:</p>
          <dl className="mt-3 space-y-2 text-sm">
            <div><dt className="font-medium">Financiamento inicial</dt><dd className="text-cinza">Recurso para implantar a restauração.</dd></div>
            <div><dt className="font-medium">Pagamento por resultado</dt><dd className="text-cinza">Parcela liberada quando uma meta ambiental é verificada.</dd></div>
            <div><dt className="font-medium">Potencial de remoção de carbono</dt><dd className="text-cinza">Estimativa que depende de metodologia e dados de campo.</dd></div>
            <div><dt className="font-medium">Crédito certificado</dt><dd className="text-cinza">Só existe após validação e verificação independentes (ex.: metodologias Verra).</dd></div>
          </dl>
          <p className="mt-3 text-xs text-cinza">Satélite e IA ajudam a monitorar, mas não certificam créditos automaticamente.</p>
        </Card>
      </section>

      <Card className="border-dashed">
        <h3 className="font-semibold text-floresta">Não somos os primeiros, e está tudo bem</h3>
        <p className="mt-2 text-sm text-grafite">
          Acorn, Agroforestree, MyFarmTrees, Agrotools, Pachama e iniciativas ligadas à Mercuria já usam satélite, IA ou carbono.
          O que queremos validar é a <b>combinação</b>: financiamento inicial + monitoramento contínuo + pagamento progressivo por metas,
          acessível para pequenas e médias propriedades e adaptado aos biomas de Mato Grosso.
        </p>
      </Card>

      <div className="flex flex-wrap gap-3">
        <Botao onClick={() => irPara('area')}>Conhecer demonstração <ArrowRight size={16} /></Botao>
        <Botao variante="secundario" onClick={() => irPara('validacao')}>Tenho interesse em participar</Botao>
      </div>
    </div>
  )
}
