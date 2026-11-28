import type { ReactNode } from 'react'
import { FlaskConical } from 'lucide-react'

export function Card({ children, className = '' }: { children: ReactNode; className?: string }) {
  return <div className={`min-w-0 rounded-xl border border-slate-200 bg-white p-4 shadow-sm sm:p-5 ${className}`}>{children}</div>
}

export function Titulo({ icone, children, sub }: { icone?: ReactNode; children: ReactNode; sub?: ReactNode }) {
  return (
    <div className="mb-5">
      <h2 className="flex items-center gap-2 text-xl font-semibold text-floresta sm:text-2xl">
        {icone}
        {children}
      </h2>
      {sub && <p className="mt-1 text-sm text-cinza">{sub}</p>}
    </div>
  )
}

/** Selo que identifica dado simulado/fictício. */
export function Simulado({ texto = 'Dado simulado' }: { texto?: string }) {
  return (
    <span className="inline-flex items-center gap-1 rounded-full border border-amber-300 bg-amber-50 px-2 py-0.5 text-xs font-medium text-amber-800">
      <FlaskConical size={12} aria-hidden />
      {texto}
    </span>
  )
}

export function Kpi({ rotulo, valor, detalhe }: { rotulo: string; valor: ReactNode; detalhe?: ReactNode }) {
  return (
    <div className="min-w-0 rounded-lg border border-slate-200 bg-white p-4">
      <div className="text-xs font-medium uppercase tracking-wide text-cinza">{rotulo}</div>
      <div className="mt-1 break-words text-xl font-semibold text-grafite sm:text-2xl">{valor}</div>
      {detalhe && <div className="mt-1 text-xs text-cinza">{detalhe}</div>}
    </div>
  )
}

export function Aviso({ children, tom = 'info' }: { children: ReactNode; tom?: 'info' | 'atencao' }) {
  const cls = tom === 'atencao' ? 'border-amber-300 bg-amber-50 text-amber-900' : 'border-claro bg-claro/50 text-floresta'
  return <div className={`rounded-lg border px-4 py-3 text-sm ${cls}`}>{children}</div>
}

export function Botao({
  children,
  onClick,
  variante = 'primario',
  disabled,
  type = 'button',
}: {
  children: ReactNode
  onClick?: () => void
  variante?: 'primario' | 'secundario' | 'perigo'
  disabled?: boolean
  type?: 'button' | 'submit'
}) {
  const base =
    'inline-flex items-center justify-center gap-2 rounded-lg px-4 py-2.5 text-sm font-semibold transition focus:outline-none focus-visible:ring-2 focus-visible:ring-esmeralda focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50'
  const v = {
    primario: 'bg-floresta text-white hover:bg-[#0f3a2d]',
    secundario: 'border border-floresta bg-white text-floresta hover:bg-claro/60',
    perigo: 'border border-perigo bg-white text-perigo hover:bg-red-50',
  }[variante]
  return (
    <button type={type} onClick={onClick} disabled={disabled} className={`${base} ${v}`}>
      {children}
    </button>
  )
}
