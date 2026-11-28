from django.contrib import admin

from .models import Alternativa, FonteRecurso, ItemCusto, ItemReceita, OportunidadeApoio, ProximoPasso, Simulacao


class AlternativaInline(admin.TabularInline):
    model = Alternativa
    extra = 0
    fields = ["nome", "modelo"]


@admin.register(Simulacao)
class SimulacaoAdmin(admin.ModelAdmin):
    list_display = ["nome_area", "municipio", "area_recuperar_ha", "alternativa_escolhida", "demonstrativo", "atualizado_em"]
    list_filter = ["demonstrativo", "bioma"]
    inlines = [AlternativaInline]


@admin.register(OportunidadeApoio)
class OportunidadeAdmin(admin.ModelAdmin):
    list_display = ["nome", "categoria", "verificada", "data_verificacao"]


for m in (ItemCusto, ItemReceita, FonteRecurso, ProximoPasso):
    admin.site.register(m)
