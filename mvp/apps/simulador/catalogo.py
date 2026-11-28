"""Modelos de referência para o plano preliminar.

BASE PEQUENA E REVISÁVEL. Todos os números abaixo (densidades de plantio, preços,
produtividades, início de produção, custos) são DEMONSTRATIVOS: ordens de grandeza
para a apresentação, sem fonte validada. Devem ser substituídos por orçamento local
e por recomendação técnica antes de qualquer decisão.

Ao aplicar um modelo, os itens são COPIADOS para a simulação, onde o produtor e o
técnico podem editar cada valor. Mudar este arquivo não altera simulações já criadas.
"""
import math
from decimal import Decimal

from apps.propriedades.models import Especie

from .models import Alternativa, EspecieAlternativa, FontePremissa, ItemCusto, ItemReceita, Simulacao

STATUS_ESPECIES = (
    "Ocorrência por bioma a conferir na Flora e Funga do Brasil (JBRJ). Início de produção e produtividade: valores demonstrativos."
)

# nome científico: (nome popular, grupo, uso, biomas de ocorrência, início produção (anos), observação)
ESPECIES = {
    "Dipteryx alata": ("Baru", "CLIMAX", "castanha (baru)", "CERRADO,TRANSICAO", 6, "Típica do Cerrado."),
    "Caryocar brasiliense": ("Pequi", "PRODUTIVA", "fruto (pequi)", "CERRADO,TRANSICAO", 7, "Típica do Cerrado."),
    "Hymenaea stigonocarpa": ("Jatobá-do-cerrado", "CLIMAX", "fruto, farinha", "CERRADO", 8, "Típica do Cerrado."),
    "Cecropia pachystachya": ("Embaúba", "PIONEIRA", "sombra e cobertura inicial", "CERRADO,PANTANAL,TRANSICAO", None, "Pioneira de crescimento rápido."),
    "Theobroma cacao": ("Cacau", "PRODUTIVA", "amêndoa (cacau)", "AMAZONIA,TRANSICAO", 3, "Nativa da Amazônia; exige sombra e água regular."),
    "Bertholletia excelsa": ("Castanha-do-brasil", "CLIMAX", "castanha", "AMAZONIA,TRANSICAO", 10, "Árvore amazônica de produção tardia."),
    "Inga edulis": ("Ingá-de-metro", "PIONEIRA", "fruto, adubação verde", "AMAZONIA", 3, "Amazônica; não usar fora da região sem avaliação."),
    "Enterolobium contortisiliquum": ("Tamboril", "PIONEIRA", "sombra, adubação", "CERRADO,PANTANAL", None, "Pioneira."),
    "Myracrodruon urundeuva": ("Aroeira", "SECUNDARIA", "madeira, mel", "CERRADO,PANTANAL", None, "Uso madeireiro depende de regras específicas."),
}


def especie(nome_cientifico):
    popular, grupo, uso, biomas, inicio, obs = ESPECIES[nome_cientifico]
    e, criada = Especie.objects.get_or_create(
        nome_cientifico=nome_cientifico,
        defaults=dict(nome_popular=popular, grupo=grupo, uso_produtivo=uso),
    )
    mudou = False
    for campo, valor in (("biomas_ocorrencia", biomas), ("inicio_producao_anos", inicio), ("compatibilidade_obs", obs), ("fonte_premissas", STATUS_ESPECIES)):
        if not getattr(e, campo):
            setattr(e, campo, valor)
            mudou = True
    if mudou or criada:
        if e.fonte_status != "VALIDADO":
            e.fonte_status = "PENDENTE"
        e.save()
    return e


# Cada modelo: valores POR HECTARE (custos e receitas), multiplicados pela área ao aplicar.
MODELOS = {
    "SAF_CERRADO": {
        "nome": "SAF com frutíferas nativas do Cerrado",
        "modelo": Alternativa.Modelo.SAF,
        "biomas": ["CERRADO", "TRANSICAO"],
        "descricao": "Linhas de árvores nativas produtivas (baru, pequi, jatobá) com pioneiras para sombra, e mandioca nas entrelinhas nos dois primeiros anos para gerar alguma renda enquanto as árvores crescem.",
        "etapas": [
            "Ano 0 · seca (ago–out): cercar, roçar a braquiária, corrigir o solo e abrir covas",
            "Ano 0 · chuvas (nov–jan): plantar mudas nativas e mandioca nas entrelinhas",
            "Anos 1 a 4: coroamento, roçada e replantio das mudas que morrerem",
            "Ano 1 e 2: colheita da mandioca",
            "A partir do ano 6: primeiras colheitas de baru; pequi a partir do ano 7",
        ],
        "pontos": [
            "Confirmar se as espécies ocorrem na região e escolher procedência das mudas",
            "Verificar se a área é APP ou Reserva Legal e o que a regra permite de uso produtivo",
            "Validar produtividade e preço do baru e do pequi com compradores locais",
        ],
        "especies": [("Dipteryx alata", 60, "produção de castanha"), ("Caryocar brasiliense", 40, "produção de fruto"),
                     ("Hymenaea stigonocarpa", 30, "fruto e diversidade"), ("Cecropia pachystachya", 100, "sombra inicial")],
        "custos": [
            ("MUDAS", "Mudas nativas (230/ha)", 230, "muda", "6.00", 0, 0, "D"),
            ("MUDAS", "Manivas de mandioca", 1, "ha", "350.00", 0, 0, "D"),
            ("PREPARO", "Roçada e gradagem leve", 1, "ha", "1200.00", 0, 0, "D"),
            ("INSUMOS", "Calcário, adubo e controle de formigas", 1, "ha", "900.00", 0, 0, "D"),
            ("MAO_OBRA", "Coveamento e plantio", 12, "diária", "120.00", 0, 0, "F"),
            ("MANUTENCAO", "Coroamento e roçada", 8, "diária", "120.00", 1, 4, "F"),
            ("MANUTENCAO", "Replantio de mudas (10%)", 23, "muda", "6.00", 1, 1, "D"),
        ],
        "custos_fixos": [
            ("ASSISTENCIA", "Visitas de assistência técnica", 4, "visita", "400.00", 0, 0),
            ("ASSISTENCIA", "Visitas de acompanhamento", 2, "visita", "400.00", 1, 3),
        ],
        "receitas": [
            (None, "Mandioca (consórcio)", "kg", 1, 1, 2, 4000, 4000, "0.70", "0.25", False),
            ("Dipteryx alata", "Amêndoa de baru", "kg", 6, 10, None, 15, 120, "40.00", "15.00", True),
            ("Caryocar brasiliense", "Pequi (fruto)", "kg", 7, 11, None, 100, 600, "2.50", "0.80", True),
        ],
    },
    "SAF_AMAZONIA": {
        "nome": "SAF de cacau com castanha",
        "modelo": Alternativa.Modelo.SAF,
        "biomas": ["AMAZONIA", "TRANSICAO"],
        "descricao": "Cacau sombreado por ingá e castanha-do-brasil, com banana nos primeiros anos para sombra e renda inicial.",
        "etapas": [
            "Ano 0 · seca: cercar, preparar e corrigir o solo",
            "Ano 0 · chuvas: plantar banana, ingá e castanha; cacau na sequência, já com sombra",
            "Anos 1 a 3: irrigação de salvamento na seca, poda e manutenção",
            "Anos 1 a 3: colheita de banana",
            "A partir do ano 3: primeiras colheitas de cacau; castanha só depois do ano 10",
        ],
        "pontos": [
            "Cacau precisa de água regular: confirmar fonte para irrigação na seca",
            "Escolher material de cacau adaptado e conferir regras sanitárias para mudas",
            "Verificar se a área é APP ou Reserva Legal e o que é permitido produzir nela",
        ],
        "especies": [("Theobroma cacao", 625, "produção de amêndoa"), ("Bertholletia excelsa", 25, "castanha (longo prazo)"),
                     ("Inga edulis", 150, "sombra e adubação")],
        "custos": [
            ("MUDAS", "Mudas de cacau (625/ha)", 625, "muda", "5.00", 0, 0, "D"),
            ("MUDAS", "Mudas de castanha e ingá (175/ha)", 175, "muda", "7.00", 0, 0, "D"),
            ("MUDAS", "Mudas de banana", 400, "muda", "3.00", 0, 0, "D"),
            ("PREPARO", "Preparo do solo", 1, "ha", "1500.00", 0, 0, "D"),
            ("INSUMOS", "Calcário, adubo e insumos", 1, "ha", "1400.00", 0, 0, "D"),
            ("INSUMOS", "Adubação de manutenção", 1, "ha", "700.00", 1, 5, "D"),
            ("MAO_OBRA", "Plantio", 15, "diária", "120.00", 0, 0, "F"),
            ("MANUTENCAO", "Poda, roçada e colheita", 15, "diária", "120.00", 1, 5, "F"),
            ("OUTRO", "Irrigação de salvamento (bomba, mangueira, energia)", 1, "ha", "900.00", 1, 3, "D"),
        ],
        "custos_fixos": [
            ("ASSISTENCIA", "Visitas de assistência técnica", 4, "visita", "450.00", 0, 0),
            ("ASSISTENCIA", "Visitas de acompanhamento", 3, "visita", "450.00", 1, 4),
        ],
        "receitas": [
            (None, "Banana (consórcio)", "kg", 1, 2, 3, 3000, 5000, "1.20", "0.40", False),
            ("Theobroma cacao", "Amêndoa de cacau seca", "kg", 3, 6, None, 60, 400, "18.00", "6.00", True),
            ("Bertholletia excelsa", "Castanha-do-brasil", "kg", 10, 15, None, 20, 200, "8.00", "2.50", True),
        ],
    },
    "RNA": {
        "nome": "Regeneração natural assistida com enriquecimento",
        "modelo": Alternativa.Modelo.RNA,
        "biomas": ["CERRADO", "AMAZONIA", "PANTANAL", "TRANSICAO"],
        "descricao": "Isolar a área, controlar o capim e deixar a vegetação nativa voltar, plantando poucas mudas produtivas onde a regeneração é fraca. Custo menor e pouca renda.",
        "etapas": [
            "Ano 0: cercar a área e fazer aceiro contra fogo",
            "Ano 0 · chuvas: coroar os regenerantes e plantar mudas de enriquecimento",
            "Anos 1 a 3: controle do capim, aceiro anual e acompanhamento da regeneração",
            "A partir do ano 7: possível colheita das espécies de enriquecimento",
        ],
        "pontos": [
            "Avaliar se há regenerantes e banco de sementes suficientes (em solo exposto costuma não haver)",
            "Definir espécies de enriquecimento adequadas à região",
            "Planejar a prevenção de fogo, principal risco desse modelo",
        ],
        "especies": [("Dipteryx alata", 20, "enriquecimento produtivo")],
        "especies_por_bioma": {"AMAZONIA": [("Bertholletia excelsa", 20, "enriquecimento produtivo")],
                               "PANTANAL": [("Enterolobium contortisiliquum", 40, "enriquecimento"), ("Myracrodruon urundeuva", 20, "enriquecimento")]},
        "custos": [
            ("MUDAS", "Mudas de enriquecimento (40/ha)", 40, "muda", "7.00", 0, 0, "D"),
            ("PREPARO", "Coroamento e controle do capim", 1, "ha", "500.00", 0, 0, "D"),
            ("MAO_OBRA", "Aceiro e roçada seletiva", 4, "diária", "120.00", 0, 3, "F"),
        ],
        "custos_fixos": [
            ("ASSISTENCIA", "Visitas de assistência técnica", 2, "visita", "400.00", 0, 0),
            ("ASSISTENCIA", "Visita anual de acompanhamento", 1, "visita", "400.00", 1, 3),
        ],
        "receitas": [
            ("Dipteryx alata", "Amêndoa de baru (enriquecimento)", "kg", 7, 11, None, 5, 40, "40.00", "15.00", True),
        ],
        "receitas_por_bioma": {"AMAZONIA": [("Bertholletia excelsa", "Castanha-do-brasil (enriquecimento)", "kg", 10, 15, None, 15, 120, "8.00", "2.50", True)],
                               "PANTANAL": []},
    },
}

CERCA_PRECO_M = "9.00"  # demonstrativo: R$ por metro de cerca de arame liso, material e mão de obra


def modelos_sugeridos(sim):
    """[(chave, modelo, compatível|None, observação)] — não força nenhuma opção."""
    saida = []
    for chave, m in MODELOS.items():
        if sim.bioma == Simulacao.Bioma.NAO_SEI:
            compat, obs = None, "Bioma não informado: compatibilidade não verificada."
        else:
            compat = sim.bioma in m["biomas"]
            obs = "" if compat else f"Modelo pensado para {', '.join(Simulacao.Bioma(b).label for b in m['biomas'])}."
        if chave == "RNA" and sim.condicao_area == Simulacao.Condicao.SOLO_EXPOSTO:
            obs = (obs + " " if obs else "") + "Em solo exposto, a regeneração natural tende a ser lenta."
        if chave == "SAF_AMAZONIA" and sim.agua in ("NAO", "NAO_SEI"):
            obs = (obs + " " if obs else "") + "Cacau depende de água na seca."
        saida.append((chave, m, compat, obs.strip()))
    return saida


def aplicar_modelo(sim, chave):
    m = MODELOS[chave]
    area = Decimal(sim.area_recuperar_ha)
    familiar = sim.mao_obra_familiar in ("SIM", "POUCA")
    bioma = sim.bioma
    alt = Alternativa.objects.create(
        simulacao=sim, nome=m["nome"], modelo=m["modelo"], descricao=m["descricao"], origem_modelo=chave,
        etapas="\n".join(m["etapas"]), pontos_avaliacao="\n".join(m["pontos"] + [
            "Áreas protegidas (APP e Reserva Legal) e usos produtivos dependem de avaliação técnica e das regras aplicáveis.",
            "Todos os preços, custos e produtividades deste plano são DEMONSTRATIVOS até serem validados.",
        ]),
    )
    especies = m.get("especies_por_bioma", {}).get(bioma, m["especies"])
    for nome_cientifico, por_ha, papel in especies:
        EspecieAlternativa.objects.create(alternativa=alt, especie=especie(nome_cientifico), mudas_por_ha=por_ha, papel=papel)

    def custo(cat, desc, qtd, un, preco, ini, fim, nat):
        natureza = ItemCusto.Natureza.DESEMBOLSO
        if nat == "F":
            natureza = ItemCusto.Natureza.TRABALHO_FAMILIAR if familiar else ItemCusto.Natureza.DESEMBOLSO
            if not familiar:
                desc += " (contratada)"
        ItemCusto.objects.create(alternativa=alt, categoria=cat, descricao=desc, quantidade=Decimal(qtd), unidade=un,
                                 preco_unitario=Decimal(preco), ano_inicio=ini, ano_fim=fim, natureza=natureza, fonte=FontePremissa.DEMONSTRATIVO)

    for cat, desc, qtd, un, preco, ini, fim, nat in m["custos"]:
        custo(cat, desc, Decimal(qtd) * area, un, preco, ini, fim, nat)
    for cat, desc, qtd, un, preco, ini, fim in m["custos_fixos"]:
        custo(cat, desc, qtd, un, preco, ini, fim, "D")
    if sim.atividade_atual and any(p in sim.atividade_atual.lower() for p in ("gado", "boi", "vaca", "leite", "pecuária", "pecuaria")) or sim.condicao_area == Simulacao.Condicao.PASTAGEM:
        perimetro = math.ceil(4 * math.sqrt(float(area) * 10000))
        custo("CERCAMENTO", "Cerca para isolar do gado (perímetro aproximado de quadrado)", perimetro, "m", CERCA_PRECO_M, 0, 0, "D")

    receitas = m["receitas"] + m.get("receitas_por_bioma", {}).get(bioma, [])
    if bioma in m.get("receitas_por_bioma", {}):
        receitas = [r for r in m["receitas"] if r[0] is None] + m["receitas_por_bioma"][bioma]
    for nome_cientifico, produto, un, ini, plena, fim, q_ini, q_plena, preco, custo_u, nativa in receitas:
        ItemReceita.objects.create(
            alternativa=alt, especie=especie(nome_cientifico) if nome_cientifico else None, produto=produto, unidade=un,
            ano_inicio=ini, ano_plena=plena, ano_fim=fim, quantidade_inicial=Decimal(q_ini) * area, quantidade_plena=Decimal(q_plena) * area,
            preco_unitario=Decimal(preco), custo_unitario=Decimal(custo_u), nativa=nativa, fonte=FontePremissa.DEMONSTRATIVO,
        )
    if sim.alternativa_escolhida_id is None:
        sim.alternativa_escolhida = alt
        sim.save(update_fields=["alternativa_escolhida", "atualizado_em"])
    return alt


def sugerir_proximos_passos(sim, resultado):
    """Três passos concretos a partir da situação simulada (editáveis depois)."""
    passos = ["Agendar visita técnica para validar espécies, área (APP/RL) e preços antes de comprar mudas."]
    if resultado.indicadores["precisa_buscar"] > 0:
        valor = f"{resultado.indicadores['precisa_buscar']:,.0f}".replace(",", ".")
        passos.append(f"Buscar R$ {valor} que ainda faltam até o ano {resultado.indicadores['ano_maior_falta']}: levar esta simulação à cooperativa, ao sindicato ou à assistência técnica.")
    else:
        passos.append("Formalizar por escrito os apoios confirmados (termo, contrato ou carta de compromisso).")
    passos.append("Reunir documentos básicos: CAR, documento da terra ou posse e CAF/DAP, exigidos pela maioria dos apoios e do crédito rural.")
    return passos
