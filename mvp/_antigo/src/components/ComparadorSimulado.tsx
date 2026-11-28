import { useEffect, useRef, useState } from 'react'

// Gera uma "imagem" NDVI sintética da área (pixels de ~10 m) para a comparação antes/depois.
// NÃO é imagem de satélite: é uma representação demonstrativa.

const W = 64
const H = 56

// Forma da área em coordenadas normalizadas (0–1), aproximando o polígono do mapa.
const forma: [number, number][] = [
  [0.08, 0.06], [0.92, 0.04], [0.97, 0.3], [0.9, 0.95], [0.12, 0.93], [0.03, 0.5],
]

function dentro(x: number, y: number) {
  let d = false
  for (let i = 0, j = forma.length - 1; i < forma.length; j = i++) {
    const [xi, yi] = forma[i]
    const [xj, yj] = forma[j]
    if (yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) d = !d
  }
  return d
}

function aleatorio(seed: number) {
  return () => {
    seed = (seed * 16807) % 2147483647
    return (seed - 1) / 2147483646
  }
}

const rampa: [number, [number, number, number]][] = [
  [0.1, [166, 124, 82]],
  [0.3, [214, 192, 120]],
  [0.45, [156, 197, 107]],
  [0.6, [63, 154, 79]],
  [0.8, [23, 92, 52]],
]
export function corNdvi(v: number): string {
  if (v <= rampa[0][0]) return `rgb(${rampa[0][1].join(',')})`
  for (let i = 1; i < rampa.length; i++) {
    const [v1, c1] = rampa[i]
    const [v0, c0] = rampa[i - 1]
    if (v <= v1) {
      const t = (v - v0) / (v1 - v0)
      return `rgb(${c0.map((c, k) => Math.round(c + (c1[k] - c) * t)).join(',')})`
    }
  }
  return `rgb(${rampa[rampa.length - 1][1].join(',')})`
}

function desenhar(canvas: HTMLCanvasElement, media: number, seed: number) {
  const ctx = canvas.getContext('2d')!
  const rnd = aleatorio(seed)
  const rndCampo = aleatorio(7) // mesma textura espacial nas duas datas
  for (let y = 0; y < H; y++) {
    for (let x = 0; x < W; x++) {
      const base = rndCampo()
      const ruido = rnd()
      if (!dentro(x / W, y / H)) {
        ctx.fillStyle = `rgb(${200 + base * 20},${205 + base * 15},${198 + base * 15})`
      } else {
        // gradiente: perto do curso d'água (lado esquerdo) recupera mais rápido
        const borda = (1 - x / W) * 0.08
        const v = media + borda - 0.04 + (base - 0.5) * 0.14 + (ruido - 0.5) * 0.06
        ctx.fillStyle = corNdvi(Math.max(0, Math.min(0.9, v)))
      }
      ctx.fillRect(x, y, 1, 1)
    }
  }
}

export default function ComparadorSimulado({ antes, depois, rotuloAntes, rotuloDepois }: { antes: number; depois: number; rotuloAntes: string; rotuloDepois: string }) {
  const refA = useRef<HTMLCanvasElement>(null)
  const refD = useRef<HTMLCanvasElement>(null)
  const [pos, setPos] = useState(50)

  useEffect(() => {
    if (refA.current) desenhar(refA.current, antes, 11)
    if (refD.current) desenhar(refD.current, depois, 23)
  }, [antes, depois])

  const estilo = { imageRendering: 'pixelated' as const }

  return (
    <div>
      <div className="relative aspect-[64/56] w-full overflow-hidden rounded-lg border border-slate-200">
        <canvas ref={refA} width={W} height={H} className="absolute inset-0 h-full w-full" style={estilo} aria-label={`NDVI simulado em ${rotuloAntes}`} />
        <canvas
          ref={refD}
          width={W}
          height={H}
          className="absolute inset-0 h-full w-full"
          style={{ ...estilo, clipPath: `inset(0 0 0 ${pos}%)` }}
          aria-label={`NDVI simulado em ${rotuloDepois}`}
        />
        <div className="pointer-events-none absolute inset-y-0 w-0.5 bg-white shadow" style={{ left: `${pos}%` }} />
        <span className="absolute left-2 top-2 rounded bg-grafite/80 px-2 py-0.5 text-xs font-medium text-white">Antes · {rotuloAntes}</span>
        <span className="absolute right-2 top-2 rounded bg-grafite/80 px-2 py-0.5 text-xs font-medium text-white">Depois · {rotuloDepois}</span>
        <span className="absolute bottom-2 left-2 rounded bg-amber-100 px-2 py-0.5 text-[11px] font-semibold text-amber-900">REPRESENTAÇÃO SIMULADA — não é imagem de satélite</span>
      </div>
      <label className="mt-3 block text-xs font-medium text-cinza">
        Arraste para comparar as duas datas
        <input type="range" min={0} max={100} value={pos} onChange={(e) => setPos(Number(e.target.value))} className="mt-1 w-full accent-floresta" />
      </label>
      <div className="mt-2 flex items-center gap-2 text-xs text-cinza">
        <span>NDVI</span>
        <div className="h-2 flex-1 rounded" style={{ background: `linear-gradient(to right, ${[0.1, 0.3, 0.45, 0.6, 0.8].map(corNdvi).join(',')})` }} />
        <span>0,1 → 0,8</span>
      </div>
    </div>
  )
}
