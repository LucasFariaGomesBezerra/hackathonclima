// Todos os dados deste arquivo são FICTÍCIOS / SIMULADOS para demonstração.
// Nenhum polígono, pessoa, empresa ou valor corresponde a um caso real.

export const projeto = {
  nome: 'Projeto Juruena',
  municipio: 'Colniza – MT',
  bioma: 'Amazônia',
  areaHa: 10,
  tipo: 'APP – margem de curso d’água',
  metodo: 'Plantio de mudas nativas + regeneração natural assistida',
  inicio: '2025-11-10',
  produtor: 'Produtor demonstrativo (fictício)',
  financiador: 'Empresa financiadora exemplo (fictícia)',
}

// Polígono ilustrativo (não corresponde a nenhum imóvel real).
export const poligono: [number, number][] = [
  [-9.4006, -59.1014],
  [-9.4005, -59.0986],
  [-9.4012, -59.0984],
  [-9.4034, -59.0987],
  [-9.4033, -59.1013],
  [-9.402, -59.1016],
]
export const centro: [number, number] = [-9.402, -59.1]

/** Área aproximada (ha) por shoelace em projeção equirretangular local. */
export function areaHa(pts: [number, number][]): number {
  const lat0 = (pts.reduce((s, p) => s + p[0], 0) / pts.length) * (Math.PI / 180)
  const mLat = 111_320
  const mLon = 111_320 * Math.cos(lat0)
  let a = 0
  for (let i = 0; i < pts.length; i++) {
    const [y1, x1] = pts[i]
    const [y2, x2] = pts[(i + 1) % pts.length]
    a += x1 * mLon * (y2 * mLat) - x2 * mLon * (y1 * mLat)
  }
  return Math.abs(a / 2) / 10_000
}

export type Observacao = {
  data: string // AAAA-MM
  ndvi: number | null // null = sem observação válida
  pixelsValidos: number // % de pixels sem nuvem/sombra
  nota?: string
}

export type CenarioId = 'favoravel' | 'insuficiente'

export const cenarios: Record<CenarioId, { nome: string; descricao: string; serie: Observacao[] }> = {
  favoravel: {
    nome: 'Cenário A · tendência favorável',
    descricao: 'Série sintética com observações regulares e crescimento do índice.',
    serie: [
      { data: '2025-11', ndvi: 0.24, pixelsValidos: 92 },
      { data: '2025-12', ndvi: 0.27, pixelsValidos: 88 },
      { data: '2026-01', ndvi: 0.31, pixelsValidos: 85 },
      { data: '2026-02', ndvi: null, pixelsValidos: 18, nota: 'Cobertura de nuvens' },
      { data: '2026-03', ndvi: 0.38, pixelsValidos: 80 },
      { data: '2026-04', ndvi: 0.42, pixelsValidos: 90 },
      { data: '2026-05', ndvi: 0.45, pixelsValidos: 95 },
      { data: '2026-06', ndvi: 0.47, pixelsValidos: 97 },
      { data: '2026-07', ndvi: 0.44, pixelsValidos: 96, nota: 'Queda compatível com estação seca' },
      { data: '2026-08', ndvi: 0.46, pixelsValidos: 94 },
      { data: '2026-09', ndvi: 0.51, pixelsValidos: 89 },
      { data: '2026-10', ndvi: 0.55, pixelsValidos: 86 },
      { data: '2026-11', ndvi: 0.59, pixelsValidos: 91 },
    ],
  },
  insuficiente: {
    nome: 'Cenário B · dados insuficientes',
    descricao: 'Série sintética com muitas nuvens: o sistema não deve recomendar aprovação.',
    serie: [
      { data: '2025-11', ndvi: 0.22, pixelsValidos: 70 },
      { data: '2025-12', ndvi: null, pixelsValidos: 12, nota: 'Cobertura de nuvens' },
      { data: '2026-01', ndvi: null, pixelsValidos: 8, nota: 'Cobertura de nuvens' },
      { data: '2026-02', ndvi: 0.25, pixelsValidos: 55 },
      { data: '2026-03', ndvi: null, pixelsValidos: 20, nota: 'Cobertura de nuvens' },
      { data: '2026-04', ndvi: null, pixelsValidos: 31, nota: 'Sombra / nuvens' },
      { data: '2026-05', ndvi: 0.31, pixelsValidos: 60 },
      { data: '2026-06', ndvi: null, pixelsValidos: 15, nota: 'Fumaça de queimadas' },
      { data: '2026-07', ndvi: null, pixelsValidos: 22, nota: 'Fumaça de queimadas' },
      { data: '2026-08', ndvi: null, pixelsValidos: 10, nota: 'Fumaça de queimadas' },
      { data: '2026-09', ndvi: 0.3, pixelsValidos: 52 },
      { data: '2026-10', ndvi: null, pixelsValidos: 25, nota: 'Cobertura de nuvens' },
      { data: '2026-11', ndvi: 0.33, pixelsValidos: 58 },
    ],
  },
}

// ---------------------------------------------------------------------------
// Regras transparentes (NÃO é IA). Limiares definidos para esta demonstração.
// ---------------------------------------------------------------------------
export const regras = {
  minPixelsValidos: 50, // % mínimo para uma observação contar
  minObsValidas: 8, // nº mínimo de observações válidas no período
  ganhoFavoravel: 0.15, // variação mínima para "tendência favorável"
  quedaAlerta: 0.03, // queda entre observações consecutivas que gera alerta
}

export type Classe = 'favoravel' | 'acompanhamento' | 'problema' | 'insuficiente'

export const classeInfo: Record<Classe, { rotulo: string; cor: string }> = {
  favoravel: { rotulo: 'Evolução compatível com a meta', cor: 'bg-esmeralda text-white' },
  acompanhamento: { rotulo: 'Necessita acompanhamento', cor: 'bg-alerta text-grafite' },
  problema: { rotulo: 'Possível problema ambiental', cor: 'bg-perigo text-white' },
  insuficiente: { rotulo: 'Dados insuficientes', cor: 'bg-cinza text-white' },
}

export function analisar(serie: Observacao[]) {
  const validas = serie.filter((o) => o.ndvi !== null && o.pixelsValidos >= regras.minPixelsValidos)
  const inicial = validas[0]?.ndvi ?? null
  const atual = validas[validas.length - 1]?.ndvi ?? null
  const variacao = inicial !== null && atual !== null ? atual - inicial : null
  const qualidade = Math.round(serie.reduce((s, o) => s + o.pixelsValidos, 0) / serie.length)

  // Inclinação por regressão linear simples (por mês) nas observações válidas
  let inclinacao: number | null = null
  if (validas.length >= 2) {
    const xs = validas.map((o) => serie.indexOf(o))
    const ys = validas.map((o) => o.ndvi as number)
    const mx = xs.reduce((a, b) => a + b, 0) / xs.length
    const my = ys.reduce((a, b) => a + b, 0) / ys.length
    let num = 0
    let den = 0
    xs.forEach((x, i) => {
      num += (x - mx) * (ys[i] - my)
      den += (x - mx) ** 2
    })
    inclinacao = den === 0 ? 0 : num / den
  }

  let classe: Classe
  if (validas.length < regras.minObsValidas || variacao === null) classe = 'insuficiente'
  else if (variacao >= regras.ganhoFavoravel && (inclinacao ?? 0) > 0) classe = 'favoravel'
  else if (variacao >= 0) classe = 'acompanhamento'
  else classe = 'problema'

  const alertas: { tipo: 'info' | 'atencao'; texto: string }[] = []
  serie.forEach((o, i) => {
    if (o.ndvi === null || o.pixelsValidos < regras.minPixelsValidos) {
      alertas.push({ tipo: 'info', texto: `${fmtMes(o.data)}: observação descartada (${o.pixelsValidos}% de pixels válidos${o.nota ? ` · ${o.nota}` : ''}).` })
      return
    }
    const ant = [...serie.slice(0, i)].reverse().find((p) => p.ndvi !== null && p.pixelsValidos >= regras.minPixelsValidos)
    if (ant && ant.ndvi !== null && ant.ndvi - o.ndvi >= regras.quedaAlerta) {
      alertas.push({
        tipo: 'atencao',
        texto: `${fmtMes(o.data)}: queda de ${(ant.ndvi - o.ndvi).toFixed(2).replace('.', ',')} no índice${o.nota ? ` (${o.nota.toLowerCase()})` : ''}. Verificar se é efeito sazonal ou dano (fogo, gado, mortalidade).`,
      })
    }
  })

  const recomendacoes: string[] = []
  if (classe === 'favoravel') {
    recomendacoes.push('Agendar vistoria técnica de campo para confirmar estabelecimento e composição da vegetação.')
    recomendacoes.push('Registrar fotos georreferenciadas e contagem amostral de mudas vivas.')
  }
  if (classe === 'acompanhamento') recomendacoes.push('Manter monitoramento mensal e revisar manutenção (coroamento, controle de formigas e capim).')
  if (classe === 'problema') recomendacoes.push('Inspeção de campo prioritária para identificar causa da perda de vegetação.')
  if (classe === 'insuficiente') {
    recomendacoes.push('Buscar novas imagens (outra data ou sensor de radar) antes de qualquer avaliação.')
    recomendacoes.push('Realizar vistoria de campo: sem dados remotos suficientes, a meta não pode ser avaliada pelo satélite.')
  }
  if (alertas.some((a) => a.tipo === 'atencao')) recomendacoes.push('Comparar a queda com o mesmo mês de anos anteriores para separar sazonalidade de dano.')

  return { validas: validas.length, total: serie.length, inicial, atual, variacao, inclinacao, qualidade, classe, alertas, recomendacoes }
}

// ---------------------------------------------------------------------------
// Financiamento progressivo (valores em centavos)
// ---------------------------------------------------------------------------
export type StatusParcela =
  | 'liberada'
  | 'elegivel'
  | 'dados_insuficientes'
  | 'aguardando_prazo'
  | 'aguardando_anterior'
  | 'revisao'

export type Parcela = {
  id: number
  nome: string
  valor: number // centavos
  meta: string
  prazo: string // AAAA-MM-DD
  abreEm: string // início da janela de verificação
  evidencias: string[]
}

export const contratoTotal = 5_000_000

export const parcelas: Parcela[] = [
  {
    id: 1,
    nome: 'Implantação inicial',
    valor: 2_000_000,
    meta: 'Contrato assinado e plano de restauração aprovado.',
    prazo: '2025-11-20',
    abreEm: '2025-11-10',
    evidencias: ['Plano de restauração (simulado)', 'Polígono da área delimitado'],
  },
  {
    id: 2,
    nome: 'Estabelecimento da vegetação',
    valor: 1_000_000,
    meta: 'Tendência favorável no monitoramento remoto + vistoria técnica confirmando estabelecimento.',
    prazo: '2026-11-30',
    abreEm: '2026-11-01',
    evidencias: ['Série NDVI de 12 meses (sintética)', 'Vistoria técnica de campo (pendente)'],
  },
  {
    id: 3,
    nome: 'Evolução ambiental',
    valor: 1_000_000,
    meta: 'Manutenção da tendência e ausência de perdas relevantes por 18 meses.',
    prazo: '2027-05-31',
    abreEm: '2027-05-01',
    evidencias: ['Monitoramento contínuo', 'Relatório técnico semestral'],
  },
  {
    id: 4,
    nome: 'Consolidação das metas',
    valor: 1_000_000,
    meta: 'Vegetação consolidada conforme plano e avaliação técnica final.',
    prazo: '2027-11-30',
    abreEm: '2027-11-01',
    evidencias: ['Avaliação técnica final', 'Relatório de consolidação'],
  },
]

export const HOJE = '2026-11-28'

export function fmtBRL(centavos: number) {
  return (centavos / 100).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })
}
export function fmtData(iso: string) {
  const [a, m, d] = iso.split('-')
  return `${d}/${m}/${a}`
}
const meses = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez']
export function fmtMes(am: string) {
  const [a, m] = am.split('-')
  return `${meses[Number(m) - 1]}/${a.slice(2)}`
}
export function fmtNum(n: number | null, casas = 2) {
  return n === null ? '—' : n.toFixed(casas).replace('.', ',')
}
