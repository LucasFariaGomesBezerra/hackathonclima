import { useEffect, useState } from 'react'
import { Activity, Banknote, ClipboardCheck, Home, MapPin, Sprout } from 'lucide-react'
import Apresentacao from './components/Apresentacao'
import Area from './components/Area'
import Monitoramento from './components/Monitoramento'
import Incentivos from './components/Incentivos'
import Validacao from './components/Validacao'
import type { CenarioId } from './data'
import { carregar, salvar } from './storage'

const abas = [
  { id: 'inicio', nome: 'Apresentação', Icone: Home },
  { id: 'area', nome: 'Área', Icone: MapPin },
  { id: 'monitoramento', nome: 'Monitoramento', Icone: Activity },
  { id: 'incentivos', nome: 'Incentivos', Icone: Banknote },
  { id: 'validacao', nome: 'Validação', Icone: ClipboardCheck },
] as const

type AbaId = (typeof abas)[number]['id']

function abaDaUrl(): AbaId {
  const h = window.location.hash.replace('#', '')
  return (abas.find((a) => a.id === h)?.id ?? 'inicio') as AbaId
}

export default function App() {
  const [aba, setAba] = useState<AbaId>(abaDaUrl)
  const [cenario, setCenario] = useState<CenarioId>(() => carregar<CenarioId>('restaura:cenario:v1', 'favoravel'))

  useEffect(() => salvar('restaura:cenario:v1', cenario), [cenario])
  useEffect(() => {
    const f = () => setAba(abaDaUrl())
    window.addEventListener('hashchange', f)
    return () => window.removeEventListener('hashchange', f)
  }, [])

  const irPara = (id: string) => {
    window.location.hash = id
    window.scrollTo({ top: 0 })
  }

  return (
    <div className="min-h-screen">
      <header className="sticky top-0 z-[1000] border-b border-slate-200 bg-white/95 backdrop-blur">
        <div className="mx-auto flex max-w-6xl flex-col gap-2 px-4 py-3 md:flex-row md:items-center md:justify-between">
          <button onClick={() => irPara('inicio')} className="flex items-center gap-2 text-left">
            <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-floresta text-white"><Sprout size={18} /></span>
            <span>
              <span className="block font-bold leading-tight text-floresta">Restaura+</span>
              <span className="block text-[11px] leading-tight text-cinza">MVP de validação · dados simulados</span>
            </span>
          </button>
          <nav className="-mx-4 overflow-x-auto px-4 md:mx-0 md:px-0" aria-label="Seções">
            <ul className="flex gap-1">
              {abas.map(({ id, nome, Icone }) => (
                <li key={id}>
                  <a
                    href={`#${id}`}
                    aria-current={aba === id ? 'page' : undefined}
                    className={`flex items-center gap-1.5 whitespace-nowrap rounded-lg px-3 py-2 text-sm font-medium ${aba === id ? 'bg-floresta text-white' : 'text-cinza hover:bg-claro/60 hover:text-floresta'}`}
                  >
                    <Icone size={16} aria-hidden /> {nome}
                  </a>
                </li>
              ))}
            </ul>
          </nav>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 py-6 sm:py-8">
        {aba === 'inicio' && <Apresentacao irPara={irPara} />}
        {aba === 'area' && <Area cenario={cenario} irPara={irPara} />}
        {aba === 'monitoramento' && <Monitoramento cenario={cenario} setCenario={setCenario} irPara={irPara} />}
        {aba === 'incentivos' && <Incentivos cenario={cenario} />}
        {aba === 'validacao' && <Validacao />}
      </main>

      <footer className="border-t border-slate-200 py-6 text-center text-xs text-cinza">
        Restaura+ · Hackathon de Clima Cuiabá 2026 · Financiar. Monitorar. Verificar. Recompensar.
        <br />
        Demonstração: projeto, pessoas, polígono, séries de NDVI e valores são fictícios. Nenhum pagamento real é realizado.
      </footer>
    </div>
  )
}
