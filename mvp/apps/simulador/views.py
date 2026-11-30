from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from apps.core import permissoes
from apps.core.models import Perfil
from apps.propriedades.models import especie_ocorre_no_bioma

from . import calculo, catalogo
from .forms import (
    AlternativaForm, AreaForm, EspecieAlternativaForm, FonteRecursoForm, ItemCustoForm, ItemReceitaForm, ParametrosForm, PassoForm,
)
from .models import Alternativa, EspecieAlternativa, FonteRecurso, ItemCusto, ItemReceita, OportunidadeApoio, ProximoPasso, Simulacao

PERFIS = (Perfil.ADMIN, Perfil.AGRICULTOR, Perfil.TECNICO)
ETAPAS = [("area", "Minha área"), ("plano", "Plano de recuperação"), ("custos", "Custos e receitas"), ("financiar", "Como financiar"), ("resumo", "Resumo e próximos passos")]


def simulacoes_visiveis(usuario):
    qs = Simulacao.objects.select_related("alternativa_escolhida")
    if usuario.e_admin:
        return qs
    filtro = Q(usuario=usuario)
    if usuario.e_tecnico:
        filtro |= Q(propriedade__tecnicos=usuario)
    if usuario.e_agricultor:
        filtro |= Q(propriedade__agricultor__usuario=usuario)
    return qs.filter(filtro).distinct()


def _sim(request, pk):
    return get_object_or_404(simulacoes_visiveis(request.user), pk=pk)


def _ctx(sim, etapa, **extra):
    feitas = {
        "area": True,
        "plano": sim.alternativas.exists(),
        "custos": sim.alternativas.filter(custos__isnull=False).exists(),
        "financiar": sim.fontes.exists(),
        "resumo": sim.passos.exists(),
    }
    return {"sim": sim, "etapa": etapa, "etapas": [(k, r, feitas[k]) for k, r in ETAPAS], **extra}


def _volta(sim, etapa, ancora=""):
    return reverse(f"simulador:{etapa}", args=[sim.pk]) + (f"#{ancora}" if ancora else "")


# ---------------------------------------------------------------------------
# Lista e etapa 1
# ---------------------------------------------------------------------------

@permissoes.perfil_requerido(*PERFIS)
def lista(request):
    sims = list(simulacoes_visiveis(request.user).prefetch_related("alternativas"))
    linhas = []
    for s in sims:
        r = calculo.calcular(s) if s.alternativas.exists() else None
        linhas.append({"s": s, "r": r})
    return render(request, "simulador/lista.html", {"linhas": linhas})


@permissoes.perfil_requerido(*PERFIS)
def nova(request):
    f = AreaForm(request.POST or None, initial={"uf": "MT"})
    if request.method == "POST" and f.is_valid():
        sim = f.save(commit=False)
        sim.usuario = request.user
        sim.save()
        messages.success(request, "Área cadastrada. Agora escolha uma ou duas alternativas de recuperação.")
        return redirect("simulador:plano", sim.pk)
    return render(request, "simulador/area.html", {"form": f, "etapas": [(k, r, False) for k, r in ETAPAS], "etapa": "area", "sim": None})


@permissoes.perfil_requerido(*PERFIS)
def area(request, pk):
    sim = _sim(request, pk)
    f = AreaForm(request.POST or None, instance=sim)
    if request.method == "POST" and f.is_valid():
        f.save()
        messages.success(request, "Dados da área atualizados. As alternativas e os valores já cadastrados foram mantidos.")
        return redirect("simulador:plano", sim.pk)
    return render(request, "simulador/area.html", _ctx(sim, "area", form=f, pontos=calculo.pontos_de_atencao(sim)))


# ---------------------------------------------------------------------------
# Etapa 2 · plano
# ---------------------------------------------------------------------------

@permissoes.perfil_requerido(*PERFIS)
def plano(request, pk):
    sim = _sim(request, pk)
    alternativas = []
    for alt in sim.alternativas.prefetch_related("especies__especie"):
        especies = []
        for ea in alt.especies.all():
            especies.append({"ea": ea, "total": ea.mudas_por_ha * sim.area_recuperar_ha, "compat": especie_ocorre_no_bioma(ea.especie, sim.bioma)})
        alternativas.append({"alt": alt, "especies": especies, "mudas": sum(e["total"] for e in especies)})
    return render(request, "simulador/plano.html", _ctx(
        sim, "plano", alternativas=alternativas, sugeridos=catalogo.modelos_sugeridos(sim),
        usados={a.origem_modelo for a in sim.alternativas.all()}, comparacao=calculo.comparar(sim) if len(alternativas) > 1 else None,
        pontos=calculo.pontos_de_atencao(sim), rotulos_bioma=dict(Simulacao.Bioma.choices),
    ))


@permissoes.perfil_requerido(*PERFIS)
@require_POST
def aplicar_modelo(request, pk):
    sim = _sim(request, pk)
    chave = request.POST.get("modelo")
    if chave not in catalogo.MODELOS:
        raise Http404
    if sim.alternativas.count() >= 3:
        messages.error(request, "Compare no máximo três alternativas. Remova uma antes de adicionar outra.")
        return redirect("simulador:plano", pk)
    alt = catalogo.aplicar_modelo(sim, chave)
    messages.success(request, f"Alternativa “{alt.nome}” criada com valores DEMONSTRATIVOS para {sim.area_recuperar_ha} ha. Revise na etapa Custos e receitas.")
    return redirect("simulador:plano", pk)


@permissoes.perfil_requerido(*PERFIS)
@require_POST
def escolher(request, pk, alt_pk):
    sim = _sim(request, pk)
    sim.alternativa_escolhida = get_object_or_404(sim.alternativas, pk=alt_pk)
    sim.save(update_fields=["alternativa_escolhida", "atualizado_em"])
    messages.success(request, f"Alternativa escolhida: {sim.alternativa_escolhida.nome}.")
    voltar = request.POST.get("voltar", "")
    if not voltar.startswith("/") or voltar.startswith("//"):
        voltar = reverse("simulador:custos", args=[pk])
    return redirect(voltar)


@permissoes.perfil_requerido(*PERFIS)
def alternativa_editar(request, pk, alt_pk):
    sim = _sim(request, pk)
    alt = get_object_or_404(sim.alternativas, pk=alt_pk)
    f = AlternativaForm(request.POST or None, instance=alt)
    if request.method == "POST" and f.is_valid():
        f.save()
        messages.success(request, "Alternativa atualizada.")
        return redirect("simulador:plano", pk)
    return render(request, "core/form.html", {"form": f, "titulo": "Editar alternativa", "sobre": sim.nome_area, "voltar": _volta(sim, "plano")})


@permissoes.perfil_requerido(*PERFIS)
@require_POST
def alternativa_excluir(request, pk, alt_pk):
    sim = _sim(request, pk)
    alt = get_object_or_404(sim.alternativas, pk=alt_pk)
    if sim.alternativa_escolhida_id == alt.pk:
        sim.alternativa_escolhida = None
        sim.save(update_fields=["alternativa_escolhida"])
    alt.delete()
    messages.success(request, "Alternativa removida.")
    return redirect("simulador:plano", pk)


@permissoes.perfil_requerido(*PERFIS)
def especie_form(request, pk, alt_pk, obj_pk=None):
    sim = _sim(request, pk)
    alt = get_object_or_404(sim.alternativas, pk=alt_pk)
    obj = get_object_or_404(alt.especies, pk=obj_pk) if obj_pk else None
    f = EspecieAlternativaForm(request.POST or None, instance=obj)
    if request.method == "POST":
        if "excluir" in request.POST and obj:
            obj.delete()
            messages.success(request, "Espécie removida da alternativa.")
            return redirect("simulador:plano", pk)
        if f.is_valid():
            e = f.save(commit=False)
            e.alternativa = alt
            if not obj and alt.especies.filter(especie=e.especie).exists():
                f.add_error("especie", "Esta espécie já está na alternativa.")
            else:
                e.save()
                messages.success(request, "Espécie salva.")
                return redirect("simulador:plano", pk)
    return render(request, "simulador/item_form.html", {"form": f, "titulo": "Espécie candidata", "sim": sim, "voltar": _volta(sim, "plano"), "obj": obj,
                                                        "aviso": "Confira se a espécie ocorre na região. Nativa do Brasil não significa adequada a qualquer bioma."})


# ---------------------------------------------------------------------------
# Etapa 3 · custos e receitas
# ---------------------------------------------------------------------------

@permissoes.perfil_requerido(*PERFIS)
def custos(request, pk):
    sim = _sim(request, pk)
    alt = sim.alternativa_ativa
    if alt is None:
        messages.error(request, "Primeiro escolha uma alternativa de plano.")
        return redirect("simulador:plano", pk)
    pf = ParametrosForm(request.POST or None, instance=sim)
    if request.method == "POST" and pf.is_valid():
        pf.save()
        messages.success(request, "Premissas da simulação atualizadas. Valores recalculados.")
        return redirect(_volta(sim, "custos", "resultado"))
    r = calculo.calcular(sim, alt)
    outro = calculo.calcular(sim, alt, Simulacao.Cenario.CONSERVADOR if sim.cenario == Simulacao.Cenario.REFERENCIA else Simulacao.Cenario.REFERENCIA)
    grafico = {
        "anos": [f"Ano {l['ano']}" for l in r.linhas],
        "custos": [-float(l["custos"]) for l in r.linhas],
        "receita": [float(l["receita"] - l["custo_venda"]) for l in r.linhas],
        "acum_operacional": [float(l["acum_operacional"]) for l in r.linhas],
        "acum_outro": [float(l["acum_operacional"]) for l in outro.linhas],
        "nome_outro": "Conservador" if sim.cenario == Simulacao.Cenario.REFERENCIA else "Referência",
    }
    return render(request, "simulador/custos.html", _ctx(
        sim, "custos", alt=alt, r=r, outro=outro, pf=pf, grafico=grafico,
        itens_custo=alt.custos.all(), itens_receita=alt.receitas.select_related("especie"),
    ))


def _item(request, pk, modelo, Form, titulo, aviso, obj_pk=None):
    sim = _sim(request, pk)
    alt = sim.alternativa_ativa
    if alt is None:
        raise Http404
    obj = get_object_or_404(modelo, pk=obj_pk, alternativa__simulacao=sim) if obj_pk else None
    f = Form(request.POST or None, instance=obj, initial={} if obj else {"ano_inicio": 0, "ano_fim": 0})
    if request.method == "POST":
        if "excluir" in request.POST and obj:
            obj.delete()
            messages.success(request, "Item removido. Valores recalculados.")
            return redirect(_volta(sim, "custos", "itens"))
        if f.is_valid():
            item = f.save(commit=False)
            if not obj:
                item.alternativa = alt
            item.save()
            messages.success(request, "Item salvo. Valores recalculados.")
            return redirect(_volta(sim, "custos", "itens"))
    return render(request, "simulador/item_form.html", {"form": f, "titulo": titulo, "sim": sim, "voltar": _volta(sim, "custos", "itens"), "obj": obj, "aviso": aviso})


@permissoes.perfil_requerido(*PERFIS)
def custo_form(request, pk, obj_pk=None):
    return _item(request, pk, ItemCusto, ItemCustoForm, "Item de custo",
                 "Ano 0 é o ano da implantação. Custo que se repete (ex.: manutenção) vale em cada ano do período. "
                 "Trabalho da família e bens próprios não saem do bolso: aparecem à parte e não entram no caixa.", obj_pk)


@permissoes.perfil_requerido(*PERFIS)
def receita_form(request, pk, obj_pk=None):
    return _item(request, pk, ItemReceita, ItemReceitaForm, "Receita produtiva",
                 "Árvores levam anos para produzir: informe o ano da primeira venda e quando a produção fica plena. "
                 "Não inclua aqui renda da atividade que a família já tem, nem crédito de carbono.", obj_pk)


# ---------------------------------------------------------------------------
# Etapa 4 · financiar
# ---------------------------------------------------------------------------

@permissoes.perfil_requerido(*PERFIS)
def financiar(request, pk):
    sim = _sim(request, pk)
    if sim.alternativa_ativa is None:
        messages.error(request, "Primeiro escolha uma alternativa de plano.")
        return redirect("simulador:plano", pk)
    r = calculo.calcular(sim)
    fontes = sim.fontes.all()
    resumo = {
        "proprio_confirmado": r.totais["proprio"],
        "apoio_confirmado": r.totais["apoio"],
        "emprestimo_confirmado": r.totais["emprestimo"],
        "pretendido": sum((f.valor * ((f.repetir_ate_ano or f.ano) - f.ano + 1) for f in fontes if f.situacao == "PRETENDIDO"), 0),
    }
    oportunidades = {}
    for o in OportunidadeApoio.objects.all():
        oportunidades.setdefault(o.get_categoria_display(), []).append(o)
    return render(request, "simulador/financiar.html", _ctx(sim, "financiar", r=r, fontes=fontes, resumo=resumo, oportunidades=oportunidades))


@permissoes.perfil_requerido(*PERFIS)
def fonte_form(request, pk, obj_pk=None):
    sim = _sim(request, pk)
    obj = get_object_or_404(sim.fontes, pk=obj_pk) if obj_pk else None
    inicial = {"tipo": request.GET.get("tipo", "PROPRIO"), "ano": 0}
    f = FonteRecursoForm(request.POST or None, instance=obj, initial=inicial)
    if request.method == "POST":
        if "excluir" in request.POST and obj:
            obj.delete()
            messages.success(request, "Fonte removida. Valores recalculados.")
            return redirect("simulador:financiar", pk)
        f.instance.simulacao = sim
        if f.is_valid():
            f.save()
            messages.success(request, "Fonte de recurso salva. Valores recalculados.")
            return redirect("simulador:financiar", pk)
    return render(request, "simulador/item_form.html", {
        "form": f, "titulo": "Fonte de recurso", "sim": sim, "voltar": _volta(sim, "financiar"), "obj": obj,
        "aviso": "Só recursos <strong>confirmados</strong> entram no caixa. Pretendidos aparecem à parte. "
                 "Empréstimo não é receita: entra no caixa e sai depois, com juros. Não preencha condições de crédito que você não recebeu do agente financeiro.",
    })


# ---------------------------------------------------------------------------
# Etapa 5 · resumo
# ---------------------------------------------------------------------------

@permissoes.perfil_requerido(*PERFIS)
def resumo(request, pk):
    sim = _sim(request, pk)
    alt = sim.alternativa_ativa
    if alt is None:
        messages.error(request, "Primeiro escolha uma alternativa de plano.")
        return redirect("simulador:plano", pk)
    r = calculo.calcular(sim)
    conservador = calculo.calcular(sim, alt, Simulacao.Cenario.CONSERVADOR)
    if not sim.passos.exists():
        for i, texto in enumerate(catalogo.sugerir_proximos_passos(sim, r)):
            ProximoPasso.objects.create(simulacao=sim, descricao=texto, ordem=i)
    incertezas = [texto for tom, texto in r.avisos if tom in ("perigo", "atencao")] + calculo.pontos_de_atencao(sim)
    demonstrativos = alt.custos.filter(fonte="DEMONSTRATIVO").count() + alt.receitas.filter(fonte="DEMONSTRATIVO").count()
    return render(request, "simulador/resumo.html", _ctx(
        sim, "resumo", alt=alt, r=r, conservador=conservador, incertezas=incertezas, demonstrativos=demonstrativos,
        hoje=date.today(), especies=alt.especies.select_related("especie"),
    ))


@permissoes.perfil_requerido(*PERFIS)
def passo_form(request, pk, obj_pk=None):
    sim = _sim(request, pk)
    obj = get_object_or_404(sim.passos, pk=obj_pk) if obj_pk else None
    f = PassoForm(request.POST or None, instance=obj)
    if request.method == "POST":
        if "excluir" in request.POST and obj:
            obj.delete()
            return redirect("simulador:resumo", pk)
        if f.is_valid():
            p = f.save(commit=False)
            p.simulacao = sim
            p.save()
            messages.success(request, "Próximo passo salvo.")
            return redirect("simulador:resumo", pk)
    return render(request, "simulador/item_form.html", {"form": f, "titulo": "Próximo passo", "sim": sim, "voltar": _volta(sim, "resumo"), "obj": obj})


@permissoes.perfil_requerido(*PERFIS)
def passos(request):
    qs = ProximoPasso.objects.filter(simulacao__in=simulacoes_visiveis(request.user)).select_related("simulacao")
    return render(request, "simulador/passos.html", {"passos": qs})


@permissoes.perfil_requerido(Perfil.ADMIN, Perfil.TECNICO)
def premissas(request):
    from apps.propriedades.models import Especie

    return render(request, "simulador/premissas.html", {
        "modelos": catalogo.MODELOS, "especies": Especie.objects.exclude(biomas_ocorrencia="").order_by("nome_popular"),
        "oportunidades": OportunidadeApoio.objects.all(), "cerca": catalogo.CERCA_PRECO_M,
    })


@permissoes.perfil_requerido(*PERFIS)
@require_POST
def excluir(request, pk):
    sim = _sim(request, pk)
    nome = str(sim)
    sim.delete()
    messages.success(request, f"Simulação “{nome}” excluída.")
    return redirect("simulador:lista")
