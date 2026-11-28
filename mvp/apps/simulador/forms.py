from django import forms

from apps.core.forms import FormRestaura

from .models import Alternativa, EspecieAlternativa, FonteRecurso, ItemCusto, ItemReceita, ProximoPasso, Simulacao


class AreaForm(FormRestaura):
    class Meta:
        model = Simulacao
        fields = ["nome_area", "municipio", "uf", "bioma", "area_total_ha", "area_recuperar_ha", "atividade_atual",
                  "condicao_area", "condicao_obs", "agua", "mao_obra_familiar", "objetivo"]
        help_texts = {
            "bioma": "Se não souber, escolha “Não sei”. O sistema não deduz o bioma pelo estado.",
            "nome_area": "Pode ser um apelido. Não pedimos CPF nem documentos para simular.",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["uf"].widget = forms.TextInput(attrs={"maxlength": 2, "style": "text-transform:uppercase"})

    def clean_uf(self):
        uf = (self.cleaned_data.get("uf") or "").upper().strip()
        if len(uf) != 2 or not uf.isalpha():
            raise forms.ValidationError("Informe a sigla do estado, com duas letras.")
        return uf


class ParametrosForm(FormRestaura):
    class Meta:
        model = Simulacao
        fields = ["horizonte_anos", "cenario", "conservador_custos_pct", "conservador_receitas_pct", "conservador_atraso_anos"]


class AlternativaForm(FormRestaura):
    class Meta:
        model = Alternativa
        fields = ["nome", "modelo", "descricao", "etapas", "pontos_avaliacao"]


class EspecieAlternativaForm(FormRestaura):
    class Meta:
        model = EspecieAlternativa
        fields = ["especie", "mudas_por_ha", "papel"]


class ItemCustoForm(FormRestaura):
    class Meta:
        model = ItemCusto
        fields = ["categoria", "descricao", "quantidade", "unidade", "preco_unitario", "ano_inicio", "ano_fim", "natureza", "fonte"]


class ItemReceitaForm(FormRestaura):
    class Meta:
        model = ItemReceita
        fields = ["produto", "especie", "unidade", "ano_inicio", "ano_plena", "ano_fim", "quantidade_inicial", "quantidade_plena",
                  "preco_unitario", "custo_unitario", "nativa", "fonte"]


class FonteRecursoForm(FormRestaura):
    class Meta:
        model = FonteRecurso
        fields = ["tipo", "situacao", "descricao", "valor", "ano", "repetir_ate_ano", "vem_da_atividade_atual",
                  "taxa_pct", "periodicidade", "prazo_periodos", "carencia_periodos", "sistema", "condicoes_origem"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["taxa_pct"].secao = "Condições do empréstimo (só para empréstimo)"
        self.fields["taxa_pct"].help_text = "Taxa do mesmo período dos pagamentos. Sem todas as condições, nenhuma parcela é calculada."


class PassoForm(FormRestaura):
    class Meta:
        model = ProximoPasso
        fields = ["descricao", "responsavel", "prazo", "concluido"]
