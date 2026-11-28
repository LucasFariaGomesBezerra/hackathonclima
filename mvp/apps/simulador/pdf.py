from django.http import HttpResponse
from django.utils import timezone
from django.utils.text import slugify

from apps.core import permissoes
from apps.core.models import Perfil
from apps.relatorios.pdf import RelatorioPDF, brl, num

from . import calculo
from .models import Simulacao


@permissoes.perfil_requerido(Perfil.ADMIN, Perfil.AGRICULTOR, Perfil.TECNICO)
def resumo_pdf(request, pk):
    from .views import _sim

    sim = _sim(request, pk)
    alt = sim.alternativa_ativa
    r = calculo.calcular(sim)
    con = calculo.calcular(sim, alt, Simulacao.Cenario.CONSERVADOR) if alt else None
    rel = RelatorioPDF(
        "Simulação de recuperação · resumo",
        f"{sim.nome_area} · {sim.municipio}/{sim.uf} · {num(sim.area_recuperar_ha, 2)} ha a recuperar · simulação nº {sim.pk}",
        ("FINANCEIRO",), sim.demonstrativo, request.user,
    )
    rel.aviso("<b>Simulação preliminar.</b> Não é diagnóstico técnico, não garante rentabilidade, financiamento, regularização ambiental nem créditos de carbono. "
              "Valores nominais, sem correção. Itens marcados como demonstrativos não têm fonte validada.")
    rel.secao("1. Minha área")
    rel.dados([
        ("Área total", f"{num(sim.area_total_ha, 2)} ha"), ("Área a recuperar", f"{num(sim.area_recuperar_ha, 2)} ha"),
        ("Bioma", sim.get_bioma_display()), ("Condição", sim.get_condicao_area_display()),
        ("Atividade atual", sim.atividade_atual), ("Objetivo", sim.get_objetivo_display()),
        ("Água", sim.get_agua_display()), ("Mão de obra familiar", sim.get_mao_obra_familiar_display()),
    ])
    if alt:
        rel.secao(f"2. Plano escolhido: {alt.nome}")
        rel.paragrafo(alt.descricao)
        rel.tabela(["Espécie", "Uso", "Mudas/ha", "Total", "Ocorrência informada"],
                   [[e.especie.nome_popular, e.papel or e.especie.uso_produtivo, e.mudas_por_ha, num(e.mudas_por_ha * sim.area_recuperar_ha),
                     e.especie.biomas_ocorrencia or "não cadastrada"] for e in alt.especies.select_related("especie")], [36, 46, 20, 22, 50])
        rel.tabela(["Etapas e cronograma"], [[e] for e in alt.etapas_lista()], [174])
        rel.tabela(["Precisa de avaliação técnica"], [[p] for p in alt.pontos_lista()], [174])
        rel.secao(f"3. Custos e receitas · cenário {r.cenario_rotulo} · horizonte de {sim.horizonte_anos} anos")
        i = r.indicadores
        rel.dados([
            ("Investimento inicial (ano 0)", f"{brl(i['investimento_inicial'])} ({brl(i['investimento_inicial_ha'])}/ha)"),
            ("Manutenção média por ano", brl(i["manutencao_media_ano"])),
            ("Receita bruta no horizonte", brl(r.totais["receita"])),
            ("Resultado operacional acumulado", brl(i["acum_operacional_final"])),
            ("Retorno do investimento", f"ano {i['ano_retorno']}" if i["ano_retorno"] is not None else f"não ocorre em {sim.horizonte_anos} anos"),
            ("Trabalho familiar e bens (fora do caixa)", brl(r.totais["nao_monetario"])),
        ])
        if con:
            rel.paragrafo(f"Cenário conservador (custos +{num(sim.conservador_custos_pct, 0)}%, vendas −{num(sim.conservador_receitas_pct, 0)}%, "
                          f"produção {sim.conservador_atraso_anos} ano(s) depois): resultado operacional acumulado {brl(con.indicadores['acum_operacional_final'])}; "
                          f"retorno {'no ano ' + str(con.indicadores['ano_retorno']) if con.indicadores['ano_retorno'] is not None else 'não ocorre no horizonte'}.", mudo=True)
        rel.tabela(["Ano", "Custos", "Receita líq.", "Operacional", "Acum. oper.", "Próprio", "Apoio", "Empréstimo", "Juros+princ.", "Saldo acum."],
                   [[l["ano"], num(l["custos"]), num(l["receita"] - l["custo_venda"]), num(l["operacional"]), num(l["acum_operacional"]),
                     num(l["proprio"]), num(l["apoio"]), num(l["emprestimo"]), num(l["juros"] + l["principal"]), num(l["acumulado"])] for l in r.linhas],
                   [10, 18, 18, 18, 19, 17, 17, 19, 19, 19])
        rel.paragrafo("Valores em R$. Receita líquida = venda de produtos menos custos de colheita e venda. Recursos próprios, apoios e empréstimos não contam como receita.", mudo=True)
    rel.secao("4. Como financiar")
    rel.dados([
        ("Recursos próprios confirmados", brl(r.totais["proprio"])), ("Apoio confirmado", brl(r.totais["apoio"])),
        ("Empréstimo confirmado", brl(r.totais["emprestimo"])), ("Ainda precisa buscar", brl(r.indicadores["precisa_buscar"])),
        ("Maior falta de caixa", f"ano {r.indicadores['ano_maior_falta']}" if r.indicadores["ano_maior_falta"] is not None else "não há"),
        ("Pretendidos (não contados)", brl(r.totais["pretendido"])),
    ])
    rel.tabela(["Fonte", "Tipo", "Situação", "Valor", "Ano"],
               [[f.descricao, f.get_tipo_display(), f.get_situacao_display(), brl(f.valor), f"{f.ano}" + (f"–{f.repetir_ate_ano}" if f.repetir_ate_ano else "")] for f in sim.fontes.all()],
               [62, 40, 26, 26, 20])
    rel.secao("5. Principais incertezas")
    for tom, texto in r.avisos:
        if tom != "info":
            rel.paragrafo(f"• {texto}")
    for texto in calculo.pontos_de_atencao(sim):
        rel.paragrafo(f"• {texto}")
    rel.secao("Próximos passos")
    rel.tabela(["Passo", "Quem", "Até"], [[p.descricao, p.responsavel, p.prazo.strftime("%d/%m/%Y") if p.prazo else "—"] for p in sim.passos.all()], [124, 30, 20])
    rel.secao("Carbono")
    rel.paragrafo("Nenhuma receita de carbono foi considerada. Créditos só seriam possíveis no futuro, se o projeto for elegível e passar por metodologia aplicável, "
                  "validação, verificação independente, emissão em registro e venda, sem garantia de comprador ou de valor.", mudo=True)
    resposta = HttpResponse(rel.gerar(), content_type="application/pdf")
    resposta["Content-Disposition"] = f'inline; filename="simulacao-{slugify(sim.nome_area)}-{timezone.localdate():%Y%m%d}.pdf"'
    return resposta
