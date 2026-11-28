"""Motor de cálculo da simulação. Tudo explícito: nenhum percentual escondido.

Convenções (também exibidas na tela):
- Ano 0 = implantação; valores nominais, sem correção nem desconto.
- Resultado operacional = receita de produtos − custos de colheita/venda − custos em dinheiro do plano.
  Recursos próprios, apoios e empréstimos NÃO entram no resultado operacional.
- Trabalho da família e contribuição em bens aparecem à parte e não entram no caixa.
- Retorno do investimento: primeiro ano em que o resultado operacional ACUMULADO fica positivo.
  Doações e empréstimos nunca contam como lucro.
- Só recursos CONFIRMADOS entram no caixa. Pretendidos aparecem em uma linha separada ("se conseguir").
- Empréstimo: taxa por período de pagamento; juros pagos durante a carência; prazo inclui a carência;
  cada parcela cai no ano em que o período termina (o empréstimo entra no início do ano informado).
"""
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal

from .models import FonteRecurso, ItemCusto, Simulacao

ZERO = Decimal("0")
PERIODOS_POR_ANO = {"ANUAL": 1, "SEMESTRAL": 2, "MENSAL": 12}


def q(v):
    return Decimal(v).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def brl(v):
    """R$ 1.234,56 (troca só os separadores do número)."""
    return "R$ " + f"{Decimal(v):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ---------------------------------------------------------------------------
# Empréstimo
# ---------------------------------------------------------------------------

def cronograma_emprestimo(fonte: FonteRecurso):
    """Lista de parcelas {periodo, ano, juros, amortizacao, parcela, saldo}. Vazio se faltar condição."""
    if not fonte.condicoes_completas:
        return []
    p = PERIODOS_POR_ANO[fonte.periodicidade]
    i = Decimal(fonte.taxa_pct) / Decimal(100)
    prazo, carencia = fonte.prazo_periodos, fonte.carencia_periodos
    n = prazo - carencia
    saldo = Decimal(fonte.valor)
    if fonte.sistema == "PRICE":
        pmt = saldo / n if i == 0 else saldo * i / (1 - (1 + i) ** -n)
    parcelas = []
    for k in range(1, prazo + 1):
        juros = saldo * i
        if k <= carencia:
            amort = ZERO
        elif fonte.sistema == "SAC":
            amort = Decimal(fonte.valor) / n
        else:
            amort = pmt - juros
        if k == prazo:
            amort = saldo  # zera arredondamentos
        saldo -= amort
        parcelas.append({
            "periodo": k, "ano": fonte.ano + (k - 1) // p, "juros": q(juros), "amortizacao": q(amort),
            "parcela": q(juros + amort), "saldo": q(max(saldo, ZERO)), "carencia": k <= carencia,
        })
    return parcelas


# ---------------------------------------------------------------------------
# Simulação
# ---------------------------------------------------------------------------

@dataclass
class Resultado:
    anos: list
    linhas: list
    cenario: str
    cenario_rotulo: str
    premissas_cenario: dict
    totais: dict
    indicadores: dict
    avisos: list = field(default_factory=list)
    custos_por_categoria: list = field(default_factory=list)
    receitas_por_produto: list = field(default_factory=list)
    emprestimos: list = field(default_factory=list)


def calcular(sim: Simulacao, alternativa=None, cenario=None) -> Resultado:
    alternativa = alternativa or sim.alternativa_ativa
    cenario = cenario or sim.cenario
    H = sim.horizonte_anos
    anos = list(range(0, H + 1))
    conservador = cenario == Simulacao.Cenario.CONSERVADOR
    f_custo = 1 + Decimal(sim.conservador_custos_pct) / 100 if conservador else Decimal(1)
    f_qtd = 1 - Decimal(sim.conservador_receitas_pct) / 100 if conservador else Decimal(1)
    atraso = sim.conservador_atraso_anos if conservador else 0

    vazio = lambda: {a: ZERO for a in anos}  # noqa: E731
    desembolso, nao_monetario, receita, custo_venda = vazio(), vazio(), vazio(), vazio()
    avisos = []
    custos_cat, receitas_prod = {}, []

    if alternativa is not None:
        for c in alternativa.custos.all():
            valor = c.valor_por_ano * f_custo
            for a in range(c.ano_inicio, c.ano_fim + 1):
                if a > H:
                    continue
                if c.natureza == ItemCusto.Natureza.DESEMBOLSO:
                    desembolso[a] += valor
                    custos_cat.setdefault(c.get_categoria_display(), ZERO)
                    custos_cat[c.get_categoria_display()] += valor
                else:
                    nao_monetario[a] += valor
            if c.ano_fim > H:
                avisos.append(("info", f"O custo “{c.descricao}” vai até o ano {c.ano_fim}, além do horizonte de {H} anos."))

        primeiro_inicio = None
        for r in alternativa.receitas.all():
            inicio = r.ano_inicio + atraso
            plena = r.ano_plena + atraso
            fim = (r.ano_fim + atraso) if r.ano_fim is not None else H
            primeiro_inicio = inicio if primeiro_inicio is None else min(primeiro_inicio, inicio)
            total_prod = ZERO
            for a in anos:
                if a < inicio or a > fim:
                    continue
                if plena > inicio and a < plena:
                    frac = Decimal(a - inicio) / Decimal(plena - inicio)
                    qtd = r.quantidade_inicial + (r.quantidade_plena - r.quantidade_inicial) * frac
                else:
                    qtd = r.quantidade_plena
                qtd = qtd * f_qtd
                receita[a] += qtd * r.preco_unitario
                custo_venda[a] += qtd * r.custo_unitario * f_custo
                total_prod += qtd * (r.preco_unitario - r.custo_unitario * f_custo)
            receitas_prod.append({"produto": r.produto, "inicio": inicio, "plena": plena, "nativa": r.nativa,
                                  "resultado": q(total_prod), "fora_horizonte": inicio > H, "fonte": r.get_fonte_display()})
            if inicio > H:
                avisos.append(("atencao", f"“{r.produto}” só começa a produzir no ano {inicio}, depois do horizonte de {H} anos: nenhuma receita dele entra nesta simulação."))
            if r.preco_unitario <= r.custo_unitario * f_custo:
                avisos.append(("atencao", f"“{r.produto}”: o custo de colheita e venda iguala ou supera o preço. A venda não gera resultado."))
        if primeiro_inicio is None:
            avisos.append(("info", "Nenhuma receita produtiva cadastrada: a simulação mostra só custos e fontes de recurso."))
        elif primeiro_inicio == 0:
            avisos.append(("info", "Há receita prevista já no ano da implantação. Confirme se é uma cultura de ciclo curto em consórcio."))
    else:
        avisos.append(("atencao", "Nenhuma alternativa de plano escolhida ainda."))

    # ---------------- fontes de recurso
    proprio, proprio_ativ, apoio, emp_entrada, juros, principal = vazio(), vazio(), vazio(), vazio(), vazio(), vazio()
    pret_entrada, pret_saida = vazio(), vazio()
    fora_horizonte_divida = ZERO
    emprestimos = []
    for f in sim.fontes.all():
        anos_f = range(f.ano, (f.repetir_ate_ano or f.ano) + 1)
        confirmado = f.situacao == FonteRecurso.Situacao.CONFIRMADO
        if f.tipo == FonteRecurso.Tipo.EMPRESTIMO:
            parcelas = cronograma_emprestimo(f)
            emprestimos.append({"fonte": f, "parcelas": parcelas, "completo": f.condicoes_completas, "faltando": f.condicoes_faltando,
                                "total_juros": sum((p["juros"] for p in parcelas), ZERO), "confirmado": confirmado})
            if not f.condicoes_completas:
                avisos.append(("atencao", f"Empréstimo “{f.descricao}”: faltam condições ({', '.join(f.condicoes_faltando)}). Nenhuma parcela foi calculada e o valor não entrou no caixa."))
                continue
            if f.ano > H:
                continue
            for p in parcelas:
                if p["ano"] > H:
                    if confirmado:
                        fora_horizonte_divida += p["parcela"]
                    continue
                if confirmado:
                    juros[p["ano"]] += p["juros"]
                    principal[p["ano"]] += p["amortizacao"]
                else:
                    pret_saida[p["ano"]] += p["parcela"]
            if confirmado:
                emp_entrada[f.ano] += f.valor
            else:
                pret_entrada[f.ano] += f.valor
            continue
        for a in anos_f:
            if a > H:
                continue
            if not confirmado:
                pret_entrada[a] += f.valor
            elif f.tipo == FonteRecurso.Tipo.PROPRIO:
                proprio[a] += f.valor
                if f.vem_da_atividade_atual:
                    proprio_ativ[a] += f.valor
            else:
                apoio[a] += f.valor
    if fora_horizonte_divida:
        avisos.append(("atencao", f"{brl(fora_horizonte_divida)} de parcelas do empréstimo vencem depois do horizonte e não aparecem no fluxo."))

    # ---------------- linhas anuais
    linhas = []
    acum_op = acum = acum_pret = ZERO
    ano_retorno = None
    teve_negativo = False
    menor, ano_menor = ZERO, None
    for a in anos:
        op = receita[a] - custo_venda[a] - desembolso[a]
        acum_op += op
        if acum_op < 0:
            teve_negativo = True
        elif ano_retorno is None and teve_negativo:
            ano_retorno = a
        entradas = proprio[a] + apoio[a] + emp_entrada[a]
        saidas_divida = juros[a] + principal[a]
        saldo = op + entradas - saidas_divida
        acum += saldo
        acum_pret += saldo + pret_entrada[a] - pret_saida[a]
        if acum < menor:
            menor, ano_menor = acum, a
        linhas.append({
            "ano": a, "custos": q(desembolso[a]), "nao_monetario": q(nao_monetario[a]), "receita": q(receita[a]),
            "custo_venda": q(custo_venda[a]), "operacional": q(op), "acum_operacional": q(acum_op),
            "proprio": q(proprio[a]), "proprio_atividade": q(proprio_ativ[a]), "apoio": q(apoio[a]), "emprestimo": q(emp_entrada[a]),
            "juros": q(juros[a]), "principal": q(principal[a]), "saldo": q(saldo), "acumulado": q(acum),
            "pretendido": q(pret_entrada[a] - pret_saida[a]), "acumulado_com_pretendidos": q(acum_pret),
        })

    total = lambda chave: sum((l[chave] for l in linhas), ZERO)  # noqa: E731
    area = Decimal(sim.area_recuperar_ha)
    total_custos = total("custos")
    anos_manut = [l["custos"] for l in linhas if l["ano"] >= 1]
    totais = {k: total(k) for k in ("custos", "nao_monetario", "receita", "custo_venda", "operacional", "proprio", "proprio_atividade",
                                    "apoio", "emprestimo", "juros", "principal", "pretendido")}
    indicadores = {
        "investimento_inicial": linhas[0]["custos"],
        "investimento_inicial_ha": q(linhas[0]["custos"] / area) if area else ZERO,
        "manutencao_media_ano": q(sum(anos_manut, ZERO) / len(anos_manut)) if anos_manut else ZERO,
        "custo_total_ha": q(total_custos / area) if area else ZERO,
        "ano_retorno": ano_retorno,
        "maior_falta": q(-menor) if menor < 0 else ZERO,
        "ano_maior_falta": ano_menor,
        "precisa_buscar": q(-menor) if menor < 0 else ZERO,
        "saldo_final": linhas[-1]["acumulado"],
        "saldo_final_com_pretendidos": linhas[-1]["acumulado_com_pretendidos"],
        "acum_operacional_final": linhas[-1]["acum_operacional"],
        "confirmados": q(totais["proprio"] + totais["apoio"] + totais["emprestimo"]),
        "horizonte": H,
    }
    if ano_retorno is None and linhas[-1]["acum_operacional"] < 0:
        avisos.append(("perigo", f"O investimento não se paga com a venda de produtos dentro de {H} anos (resultado operacional acumulado: {brl(linhas[-1]['acum_operacional'])})."))
    if menor < 0:
        avisos.append(("atencao", f"Com os recursos confirmados, falta dinheiro: a maior falta de caixa é de {brl(-menor)} no ano {ano_menor}."))
    if totais["proprio_atividade"]:
        avisos.append(("info", "Parte do aporte próprio vem da atividade atual da família (ex.: leite, gado). Ela entra só como fonte de recurso, não como receita da recuperação."))

    return Resultado(
        anos=anos, linhas=linhas, cenario=cenario, cenario_rotulo=Simulacao.Cenario(cenario).label.lower(),
        premissas_cenario={"conservador": conservador, "custos_pct": sim.conservador_custos_pct, "receitas_pct": sim.conservador_receitas_pct, "atraso": sim.conservador_atraso_anos},
        totais={k: q(v) for k, v in totais.items()}, indicadores=indicadores, avisos=avisos,
        custos_por_categoria=sorted(({"categoria": k, "valor": q(v)} for k, v in custos_cat.items()), key=lambda d: -d["valor"]),
        receitas_por_produto=receitas_prod, emprestimos=emprestimos,
    )


def comparar(sim: Simulacao):
    """Resumo das alternativas nos dois cenários, para a escolha."""
    saida = []
    for alt in sim.alternativas.all():
        ref = calcular(sim, alt, Simulacao.Cenario.REFERENCIA)
        con = calcular(sim, alt, Simulacao.Cenario.CONSERVADOR)
        saida.append({"alt": alt, "ref": ref.indicadores, "con": con.indicadores, "ref_totais": ref.totais})
    return saida


def pontos_de_atencao(sim: Simulacao):
    """Avisos sobre os dados da área (independem do cálculo)."""
    p = []
    if sim.bioma == Simulacao.Bioma.NAO_SEI:
        p.append("Bioma não informado: não é possível conferir se as espécies sugeridas ocorrem na região. Confirme com o técnico.")
    if sim.agua in ("NAO", "NAO_SEI"):
        p.append("Água indisponível ou desconhecida: mudas podem precisar de irrigação de salvamento na seca, um custo que pode não estar no plano.")
    if sim.mao_obra_familiar in ("NAO", "NAO_SEI"):
        p.append("Mão de obra da família incerta: o trabalho talvez precise ser contratado, o que aumenta o desembolso.")
    if sim.condicao_area == Simulacao.Condicao.SOLO_EXPOSTO:
        p.append("Solo exposto: a regeneração natural sozinha tende a ser lenta; o preparo e a correção do solo pesam no custo.")
    if sim.objetivo == Simulacao.Objetivo.REGULARIZAR:
        p.append("Em APP e Reserva Legal, o uso produtivo tem regras próprias. Confirme o que é permitido antes de contar com receitas.")
    return p
