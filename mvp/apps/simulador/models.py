"""Simulação econômica da recuperação de uma área (MVP enxuto).

Convenções:
- Ano 0 = ano da implantação. Os anos 1..H são os seguintes. H = horizonte da simulação.
- Valores em reais correntes, sem correção monetária nem desconto.
- Itens de custo marcados como trabalho familiar ou contribuição em bens NÃO entram no caixa;
  aparecem separados, para mostrar o esforço total sem contá-lo duas vezes.
"""
from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from apps.core.models import RegistroBase

POSITIVO = [MinValueValidator(Decimal("0"))]


class FontePremissa(models.TextChoices):
    DEMONSTRATIVO = "DEMONSTRATIVO", "Demonstrativo (sem fonte validada)"
    PENDENTE = "PENDENTE", "Pendente de validação técnica"
    INFORMADO = "INFORMADO", "Informado pelo produtor"
    ORCAMENTO = "ORCAMENTO", "Orçamento ou cotação real"


class Simulacao(RegistroBase):
    class Bioma(models.TextChoices):
        CERRADO = "CERRADO", "Cerrado"
        AMAZONIA = "AMAZONIA", "Amazônia"
        PANTANAL = "PANTANAL", "Pantanal"
        TRANSICAO = "TRANSICAO", "Transição Amazônia-Cerrado"
        NAO_SEI = "NAO_SEI", "Não sei"

    class Condicao(models.TextChoices):
        PASTAGEM = "PASTAGEM", "Pastagem degradada"
        SOLO_EXPOSTO = "SOLO_EXPOSTO", "Solo exposto"
        OUTRA = "OUTRA", "Outra"

    class SimNao(models.TextChoices):
        SIM = "SIM", "Sim"
        POUCA = "POUCA", "Pouca / em parte"
        NAO = "NAO", "Não"
        NAO_SEI = "NAO_SEI", "Não sei"

    class Objetivo(models.TextChoices):
        RENDA = "RENDA", "Gerar renda com a área recuperada"
        REGULARIZAR = "REGULARIZAR", "Recuperar área exigida por lei (APP/RL)"
        AGUA = "AGUA", "Proteger nascente ou água"
        SOLO = "SOLO", "Recuperar o solo para produzir"
        OUTRO = "OUTRO", "Outro"

    class Cenario(models.TextChoices):
        REFERENCIA = "REFERENCIA", "Referência"
        CONSERVADOR = "CONSERVADOR", "Conservador"

    # Etapa 1 · Minha área
    nome_area = models.CharField("nome ou identificação da propriedade", max_length=160)
    municipio = models.CharField("município", max_length=120)
    uf = models.CharField("UF", max_length=2, default="MT")
    bioma = models.CharField("bioma", max_length=20, choices=Bioma.choices, default=Bioma.NAO_SEI)
    area_total_ha = models.DecimalField("área total (ha)", max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    area_recuperar_ha = models.DecimalField("área que pretende recuperar (ha)", max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    atividade_atual = models.CharField("atividade produtiva atual", max_length=200, help_text="Ex.: gado de leite, horta, mandioca.")
    condicao_area = models.CharField("condição da área a recuperar", max_length=20, choices=Condicao.choices)
    condicao_obs = models.CharField("detalhe da condição (opcional)", max_length=200, blank=True)
    agua = models.CharField("tem água disponível para a área?", max_length=10, choices=SimNao.choices, default=SimNao.NAO_SEI)
    mao_obra_familiar = models.CharField("tem mão de obra da família para o trabalho?", max_length=10, choices=SimNao.choices, default=SimNao.NAO_SEI)
    objetivo = models.CharField("objetivo principal", max_length=20, choices=Objetivo.choices)
    propriedade = models.ForeignKey(
        "propriedades.Propriedade", verbose_name="propriedade cadastrada (opcional)", null=True, blank=True,
        on_delete=models.SET_NULL, related_name="simulacoes",
    )

    # Etapa 3 · parâmetros da simulação (visíveis e editáveis)
    horizonte_anos = models.PositiveSmallIntegerField("horizonte da simulação (anos)", default=10, validators=[MinValueValidator(1), MaxValueValidator(30)])
    cenario = models.CharField("cenário exibido", max_length=20, choices=Cenario.choices, default=Cenario.REFERENCIA)
    conservador_custos_pct = models.DecimalField(
        "cenário conservador: aumento dos custos (%)", max_digits=5, decimal_places=1, default=Decimal("20"), validators=[MinValueValidator(0), MaxValueValidator(200)]
    )
    conservador_receitas_pct = models.DecimalField(
        "cenário conservador: redução da quantidade vendida (%)", max_digits=5, decimal_places=1, default=Decimal("30"), validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    conservador_atraso_anos = models.PositiveSmallIntegerField("cenário conservador: atraso no início da produção (anos)", default=1, validators=[MaxValueValidator(10)])

    alternativa_escolhida = models.ForeignKey(
        "simulador.Alternativa", verbose_name="alternativa escolhida", null=True, blank=True, on_delete=models.SET_NULL, related_name="+"
    )
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="simulacoes")
    observacoes = models.TextField("observações", blank=True)

    class Meta:
        verbose_name = "simulação"
        verbose_name_plural = "simulações"
        ordering = ["-atualizado_em"]

    def __str__(self):
        return self.nome_area

    def clean(self):
        if self.area_total_ha and self.area_recuperar_ha and self.area_recuperar_ha > self.area_total_ha:
            raise ValidationError({"area_recuperar_ha": "A área a recuperar não pode ser maior que a área total."})

    @property
    def alternativa_ativa(self):
        return self.alternativa_escolhida or self.alternativas.first()


class Alternativa(models.Model):
    class Modelo(models.TextChoices):
        SAF = "SAF", "Sistema agroflorestal (SAF)"
        RNA = "RNA", "Regeneração natural assistida"
        PLANTIO = "PLANTIO", "Plantio de nativas em área total"
        ENRIQUECIMENTO = "ENRIQUECIMENTO", "Enriquecimento com espécies produtivas"

    simulacao = models.ForeignKey(Simulacao, on_delete=models.CASCADE, related_name="alternativas")
    nome = models.CharField("nome", max_length=120)
    modelo = models.CharField("modelo de recuperação", max_length=20, choices=Modelo.choices)
    descricao = models.TextField("como funciona", blank=True)
    etapas = models.TextField("etapas de implantação e manutenção", blank=True, help_text="Uma etapa por linha: 'Ano 0 · Preparo da área'.")
    pontos_avaliacao = models.TextField("pontos que precisam de avaliação técnica", blank=True, help_text="Um por linha.")
    origem_modelo = models.CharField("modelo de referência usado", max_length=60, blank=True)

    class Meta:
        verbose_name = "alternativa de plano"
        verbose_name_plural = "alternativas de plano"
        ordering = ["pk"]

    def __str__(self):
        return f"{self.nome} · {self.simulacao}"

    def etapas_lista(self):
        return [l.strip() for l in self.etapas.splitlines() if l.strip()]

    def pontos_lista(self):
        return [l.strip() for l in self.pontos_avaliacao.splitlines() if l.strip()]


class EspecieAlternativa(models.Model):
    alternativa = models.ForeignKey(Alternativa, on_delete=models.CASCADE, related_name="especies")
    especie = models.ForeignKey("propriedades.Especie", on_delete=models.PROTECT, related_name="+")
    mudas_por_ha = models.PositiveIntegerField("mudas ou covas por hectare", default=0)
    papel = models.CharField("papel no plano", max_length=120, blank=True, help_text="Ex.: produção de castanha, sombra, adubação.")

    class Meta:
        verbose_name = "espécie candidata"
        verbose_name_plural = "espécies candidatas"
        unique_together = [("alternativa", "especie")]


class ItemCusto(models.Model):
    class Categoria(models.TextChoices):
        MUDAS = "MUDAS", "Mudas ou sementes"
        PREPARO = "PREPARO", "Preparo da área"
        CERCAMENTO = "CERCAMENTO", "Cercamento"
        MAO_OBRA = "MAO_OBRA", "Mão de obra"
        INSUMOS = "INSUMOS", "Insumos"
        ASSISTENCIA = "ASSISTENCIA", "Assistência técnica"
        MANUTENCAO = "MANUTENCAO", "Manutenção e replantio"
        OUTRO = "OUTRO", "Outro"

    class Natureza(models.TextChoices):
        DESEMBOLSO = "DESEMBOLSO", "Desembolso (sai dinheiro)"
        TRABALHO_FAMILIAR = "TRABALHO_FAMILIAR", "Trabalho da família (não sai dinheiro)"
        BENS = "BENS", "Contribuição em bens (não sai dinheiro)"

    alternativa = models.ForeignKey(Alternativa, on_delete=models.CASCADE, related_name="custos")
    categoria = models.CharField("categoria", max_length=20, choices=Categoria.choices)
    descricao = models.CharField("descrição", max_length=160)
    quantidade = models.DecimalField("quantidade", max_digits=12, decimal_places=2, validators=POSITIVO)
    unidade = models.CharField("unidade", max_length=30, help_text="Ex.: muda, m, diária, ha, visita.")
    preco_unitario = models.DecimalField("preço unitário (R$)", max_digits=12, decimal_places=2, validators=POSITIVO)
    ano_inicio = models.PositiveSmallIntegerField("do ano", default=0, help_text="0 = ano da implantação.")
    ano_fim = models.PositiveSmallIntegerField("até o ano", default=0, help_text="Igual ao início para custo único. O valor se repete em cada ano do período.")
    natureza = models.CharField("natureza", max_length=20, choices=Natureza.choices, default=Natureza.DESEMBOLSO)
    fonte = models.CharField("origem da premissa", max_length=20, choices=FontePremissa.choices, default=FontePremissa.DEMONSTRATIVO)

    class Meta:
        verbose_name = "item de custo"
        verbose_name_plural = "itens de custo"
        ordering = ["ano_inicio", "categoria", "pk"]

    def __str__(self):
        return self.descricao

    @property
    def valor_por_ano(self):
        return (self.quantidade or 0) * (self.preco_unitario or 0)

    @property
    def total(self):
        return self.valor_por_ano * (self.ano_fim - self.ano_inicio + 1)

    def clean(self):
        if self.ano_inicio is not None and self.ano_fim is not None and self.ano_fim < self.ano_inicio:
            raise ValidationError({"ano_fim": "O ano final não pode ser anterior ao inicial."})
        if self.quantidade is not None and self.quantidade <= 0:
            raise ValidationError({"quantidade": "Informe uma quantidade maior que zero."})


class ItemReceita(models.Model):
    alternativa = models.ForeignKey(Alternativa, on_delete=models.CASCADE, related_name="receitas")
    especie = models.ForeignKey("propriedades.Especie", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    produto = models.CharField("produto", max_length=120)
    unidade = models.CharField("unidade de venda", max_length=30, help_text="Ex.: kg, caixa, saca.")
    ano_inicio = models.PositiveSmallIntegerField("início da produção (ano)", help_text="Ano em que a primeira venda é possível. 0 = ano da implantação.")
    ano_plena = models.PositiveSmallIntegerField("produção plena a partir do ano", help_text="Entre o início e este ano, a quantidade cresce em linha reta.")
    ano_fim = models.PositiveSmallIntegerField("última produção no ano", null=True, blank=True, help_text="Vazio = produz até o fim do horizonte. Use para culturas temporárias.")
    quantidade_plena = models.DecimalField("quantidade vendável por ano na produção plena", max_digits=12, decimal_places=2, validators=POSITIVO)
    quantidade_inicial = models.DecimalField("quantidade vendável no primeiro ano", max_digits=12, decimal_places=2, validators=POSITIVO)
    preco_unitario = models.DecimalField("preço de venda (R$ por unidade)", max_digits=12, decimal_places=2, validators=POSITIVO)
    custo_unitario = models.DecimalField(
        "custo de colheita, processamento e venda (R$ por unidade)", max_digits=12, decimal_places=2, default=0, validators=POSITIVO
    )
    nativa = models.BooleanField("produto de espécie nativa", default=True, help_text="Desmarque para culturas de consórcio (ex.: mandioca nos primeiros anos).")
    fonte = models.CharField("origem da premissa", max_length=20, choices=FontePremissa.choices, default=FontePremissa.DEMONSTRATIVO)

    class Meta:
        verbose_name = "item de receita"
        verbose_name_plural = "itens de receita"
        ordering = ["ano_inicio", "pk"]

    def __str__(self):
        return self.produto

    def clean(self):
        erros = {}
        if self.ano_inicio is not None and self.ano_plena is not None and self.ano_plena < self.ano_inicio:
            erros["ano_plena"] = "A produção plena não pode começar antes do início da produção."
        if self.ano_fim is not None and self.ano_inicio is not None and self.ano_fim < self.ano_inicio:
            erros["ano_fim"] = "A última produção não pode ser antes do início."
        if self.quantidade_inicial is not None and self.quantidade_plena is not None and self.quantidade_inicial > self.quantidade_plena:
            erros["quantidade_inicial"] = "A quantidade inicial não pode passar da quantidade plena."
        if self.preco_unitario is not None and self.custo_unitario is not None and self.preco_unitario <= 0:
            erros["preco_unitario"] = "Informe um preço maior que zero."
        if erros:
            raise ValidationError(erros)


class FonteRecurso(models.Model):
    class Tipo(models.TextChoices):
        PROPRIO = "PROPRIO", "Recurso próprio da família"
        APOIO = "APOIO", "Apoio não reembolsável (doação, PSA, edital)"
        EMPRESTIMO = "EMPRESTIMO", "Empréstimo (precisa ser pago)"

    class Situacao(models.TextChoices):
        CONFIRMADO = "CONFIRMADO", "Confirmado"
        PRETENDIDO = "PRETENDIDO", "Pretendido / em busca"

    class Sistema(models.TextChoices):
        SAC = "SAC", "SAC (amortização constante)"
        PRICE = "PRICE", "Price (parcelas iguais)"

    class Periodicidade(models.TextChoices):
        ANUAL = "ANUAL", "Anual"
        SEMESTRAL = "SEMESTRAL", "Semestral"
        MENSAL = "MENSAL", "Mensal"

    simulacao = models.ForeignKey(Simulacao, on_delete=models.CASCADE, related_name="fontes")
    tipo = models.CharField("tipo", max_length=20, choices=Tipo.choices)
    descricao = models.CharField("descrição / de onde vem", max_length=200)
    valor = models.DecimalField("valor (R$)", max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    ano = models.PositiveSmallIntegerField("ano em que o dinheiro entra", default=0)
    repetir_ate_ano = models.PositiveSmallIntegerField("repetir até o ano (opcional)", null=True, blank=True, help_text="Para aportes anuais da família.")
    situacao = models.CharField("situação", max_length=20, choices=Situacao.choices, default=Situacao.PRETENDIDO)
    vem_da_atividade_atual = models.BooleanField(
        "vem da renda da atividade atual (ex.: leite, gado)", default=False,
        help_text="Essa renda NÃO é atribuída à recuperação: entra só como capacidade de aporte da família.",
    )
    # Condições do empréstimo: sem todas elas, nenhuma parcela é calculada.
    taxa_pct = models.DecimalField("taxa de juros (% por período)", max_digits=6, decimal_places=3, null=True, blank=True, validators=POSITIVO)
    periodicidade = models.CharField("periodicidade dos pagamentos e da taxa", max_length=10, choices=Periodicidade.choices, blank=True)
    prazo_periodos = models.PositiveSmallIntegerField("prazo total (em períodos, incluindo carência)", null=True, blank=True)
    carencia_periodos = models.PositiveSmallIntegerField("carência (em períodos)", null=True, blank=True)
    sistema = models.CharField("forma de pagamento", max_length=10, choices=Sistema.choices, blank=True)
    condicoes_origem = models.CharField(
        "de onde vêm as condições do empréstimo", max_length=200, blank=True,
        help_text="Ex.: proposta do agente financeiro, de DD/MM/AAAA. Se forem hipotéticas, diga isso.",
    )

    class Meta:
        verbose_name = "fonte de recurso"
        verbose_name_plural = "fontes de recurso"
        ordering = ["situacao", "ano", "pk"]

    def __str__(self):
        return f"{self.get_tipo_display()} · {self.descricao}"

    @property
    def condicoes_completas(self):
        return self.tipo == self.Tipo.EMPRESTIMO and all(
            v not in (None, "") for v in (self.taxa_pct, self.periodicidade, self.prazo_periodos, self.carencia_periodos, self.sistema)
        )

    @property
    def condicoes_faltando(self):
        nomes = {"taxa_pct": "taxa", "periodicidade": "periodicidade", "prazo_periodos": "prazo", "carencia_periodos": "carência", "sistema": "forma de pagamento"}
        return [r for c, r in nomes.items() if getattr(self, c) in (None, "")]

    def clean(self):
        erros = {}
        if self.repetir_ate_ano is not None and self.ano is not None and self.repetir_ate_ano < self.ano:
            erros["repetir_ate_ano"] = "O ano final não pode ser anterior ao ano de entrada."
        if self.tipo == self.Tipo.EMPRESTIMO:
            if self.repetir_ate_ano:
                erros["repetir_ate_ano"] = "Empréstimo entra uma única vez."
            if self.prazo_periodos is not None and self.carencia_periodos is not None and self.carencia_periodos >= self.prazo_periodos:
                erros["carencia_periodos"] = "A carência precisa ser menor que o prazo total."
            if self.vem_da_atividade_atual:
                erros["vem_da_atividade_atual"] = "Só se aplica a recurso próprio."
        elif self.tipo != self.Tipo.PROPRIO and self.vem_da_atividade_atual:
            erros["vem_da_atividade_atual"] = "Só se aplica a recurso próprio."
        if erros:
            raise ValidationError(erros)


class ProximoPasso(models.Model):
    simulacao = models.ForeignKey(Simulacao, on_delete=models.CASCADE, related_name="passos")
    descricao = models.CharField("próximo passo", max_length=250)
    responsavel = models.CharField("quem faz", max_length=120, blank=True)
    prazo = models.DateField("até quando", null=True, blank=True)
    concluido = models.BooleanField("concluído", default=False)
    ordem = models.PositiveSmallIntegerField(default=0)

    class Meta:
        verbose_name = "próximo passo"
        verbose_name_plural = "próximos passos"
        ordering = ["concluido", "ordem", "pk"]

    def __str__(self):
        return self.descricao


class OportunidadeApoio(models.Model):
    """Caminhos de financiamento. Só é 'verificada' quando há fonte oficial e data de verificação."""

    class Categoria(models.TextChoices):
        NAO_REEMBOLSAVEL = "NAO_REEMBOLSAVEL", "Apoio não reembolsável"
        EDITAL = "EDITAL", "Editais"
        PSA = "PSA", "Pagamento por serviços ambientais (PSA)"
        CREDITO = "CREDITO", "Cooperativas e crédito rural"
        ASSISTENCIA = "ASSISTENCIA", "Associações e assistência técnica"

    categoria = models.CharField("categoria", max_length=20, choices=Categoria.choices)
    nome = models.CharField("nome", max_length=200)
    verificada = models.BooleanField("informação verificada em fonte oficial", default=False)
    fonte_oficial = models.CharField("fonte oficial", max_length=300, blank=True)
    data_verificacao = models.DateField("data da verificação", null=True, blank=True)
    abrangencia = models.CharField("abrangência", max_length=300, blank=True)
    requisitos = models.TextField("requisitos", blank=True)
    documentos = models.TextField("documentos", blank=True)
    proximo_passo = models.CharField("próximo passo", max_length=300, blank=True)
    situacao = models.CharField("situação atual", max_length=200, blank=True)
    aplica_a = models.CharField("quando se aplica", max_length=300, blank=True)
    ordem = models.PositiveSmallIntegerField(default=0)

    class Meta:
        verbose_name = "caminho de financiamento"
        verbose_name_plural = "caminhos de financiamento"
        ordering = ["ordem", "pk"]

    def __str__(self):
        return self.nome

    def clean(self):
        if self.verificada and (not self.fonte_oficial or not self.data_verificacao):
            raise ValidationError("Oportunidade verificada exige fonte oficial e data de verificação.")
