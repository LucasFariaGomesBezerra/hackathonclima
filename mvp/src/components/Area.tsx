import { useState } from 'react'
import { MapContainer, Polygon, TileLayer, Tooltip } from 'react-leaflet'
import { ArrowRight, MapPin } from 'lucide-react'
import { analisar, areaHa, centro, cenarios, classeInfo, fmtData, fmtMes, fmtNum, poligono, projeto, type CenarioId } from '../data'
import ComparadorSimulado from './ComparadorSimulado'
import { Botao, Card, Simulado, Titulo } from './ui'

const camadas = {
  satelite: {
    nome: 'Satélite (mapa-base)',
    url: 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
    attr: 'Imagens © Esri, Maxar, Earthstar Geographics',
  },
  mapa: {
    nome: 'Mapa',
    url: 'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',
    attr: '© colaboradores do OpenStreetMap',
  },
}

export default function Area({ cenario, irPara }: { cenario: CenarioId; irPara: (aba: string) => void }) {
  const [camada, setCamada] = useState<keyof typeof camadas>('satelite')
  const serie = cenarios[cenario].serie
  const a = analisar(serie)
  const validas = serie.filter((o) => o.ndvi !== null)
  const primeira = validas[0]
  const ultima = validas[validas.length - 1]

  const info: [string, string][] = [
    ['Projeto', projeto.nome],
    ['Município', projeto.municipio],
    ['Bioma', projeto.bioma],
    ['Área monitorada', `${projeto.areaHa} ha (polígono ≈ ${fmtNum(areaHa(poligono), 1)} ha)`],
    ['Tipo de restauração', projeto.tipo],
    ['Método', projeto.metodo],
    ['Data de início', fmtData(projeto.inicio)],
    ['Produtor', projeto.produtor],
    ['Financiador', projeto.financiador],
  ]

  return (
    <div>
      <Titulo icone={<MapPin size={22} />} sub="Propriedade demonstrativa em Mato Grosso. Nome, pessoas, polígono e valores são fictícios.">
        Área em restauração
      </Titulo>

      <div className="grid gap-5 lg:grid-cols-5">
        <Card className="lg:col-span-2">
          <div className="mb-3 flex flex-wrap items-center gap-2">
            <h3 className="font-semibold text-floresta">{projeto.nome}</h3>
            <Simulado texto="Projeto fictício" />
          </div>
          <dl className="divide-y divide-slate-100 text-sm">
            {info.map(([k, v]) => (
              <div key={k} className="grid grid-cols-5 gap-2 py-2">
                <dt className="col-span-2 text-cinza">{k}</dt>
                <dd className="col-span-3 font-medium">{v}</dd>
              </div>
            ))}
            <div className="grid grid-cols-5 gap-2 py-2">
              <dt className="col-span-2 text-cinza">Situação ambiental</dt>
              <dd className="col-span-3">
                <span className={`rounded-full px-2 py-0.5 text-xs font-semibold ${classeInfo[a.classe].cor}`}>{classeInfo[a.classe].rotulo}</span>
              </dd>
            </div>
          </dl>
        </Card>

        <Card className="lg:col-span-3">
          <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
            <h3 className="font-semibold text-floresta">Delimitação da área</h3>
            <div className="flex rounded-lg border border-slate-200 p-0.5 text-xs" role="group" aria-label="Camada do mapa">
              {(Object.keys(camadas) as (keyof typeof camadas)[]).map((k) => (
                <button
                  key={k}
                  onClick={() => setCamada(k)}
                  aria-pressed={camada === k}
                  className={`rounded-md px-3 py-1 font-medium ${camada === k ? 'bg-floresta text-white' : 'text-cinza hover:text-floresta'}`}
                >
                  {camadas[k].nome}
                </button>
              ))}
            </div>
          </div>
          <div className="h-80 overflow-hidden rounded-lg border border-slate-200">
            <MapContainer center={centro} zoom={16} scrollWheelZoom={false} className="h-full w-full">
              <TileLayer key={camada} url={camadas[camada].url} attribution={camadas[camada].attr} maxZoom={18} />
              <Polygon positions={poligono} pathOptions={{ color: '#24A36D', weight: 3, fillOpacity: 0.15 }}>
                <Tooltip sticky>{projeto.nome} · {projeto.areaHa} ha (ilustrativo)</Tooltip>
              </Polygon>
            </MapContainer>
          </div>
          <p className="mt-2 text-xs text-cinza">
            Polígono ilustrativo, não corresponde a um imóvel real. O mapa-base de satélite tem data indefinida e <b>não é a imagem analisada</b>.
          </p>
        </Card>
      </div>

      <Card className="mt-5">
        <div className="mb-3 flex flex-wrap items-center gap-2">
          <h3 className="font-semibold text-floresta">Comparação temporal da vegetação</h3>
          <Simulado />
        </div>
        <div className="grid gap-5 md:grid-cols-2">
          <ComparadorSimulado
            antes={primeira?.ndvi ?? 0.2}
            depois={ultima?.ndvi ?? 0.2}
            rotuloAntes={primeira ? fmtMes(primeira.data) : '—'}
            rotuloDepois={ultima ? fmtMes(ultima.data) : '—'}
          />
          <div className="space-y-3 text-sm">
            <p>
              Mesma área, mesma escala, duas datas. Cada quadrado representa um pixel de ~10 m, como no satélite <b>Sentinel-2</b>, colorido pelo
              índice de vegetação (NDVI).
            </p>
            <div className="grid grid-cols-2 gap-3">
              <div className="rounded-lg bg-natural p-3">
                <div className="text-xs text-cinza">NDVI médio · {primeira ? fmtMes(primeira.data) : '—'}</div>
                <div className="text-xl font-semibold">{fmtNum(primeira?.ndvi ?? null)}</div>
              </div>
              <div className="rounded-lg bg-natural p-3">
                <div className="text-xs text-cinza">NDVI médio · {ultima ? fmtMes(ultima.data) : '—'}</div>
                <div className="text-xl font-semibold">{fmtNum(ultima?.ndvi ?? null)}</div>
              </div>
            </div>
            <p className="text-xs text-cinza">
              Próxima versão: buscar as cenas reais do Sentinel-2 (Copernicus Data Space) para este polígono e calcular o NDVI com as bandas B8 e B4.
            </p>
            <Botao onClick={() => irPara('monitoramento')}>Ver monitoramento <ArrowRight size={16} /></Botao>
          </div>
        </div>
      </Card>
    </div>
  )
}
