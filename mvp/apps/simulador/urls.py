from django.urls import path

from . import views
from .pdf import resumo_pdf

app_name = "simulador"

urlpatterns = [
    path("", views.lista, name="lista"),
    path("nova/", views.nova, name="nova"),
    path("passos/", views.passos, name="passos"),
    path("premissas/", views.premissas, name="premissas"),
    path("<int:pk>/", views.area, name="area"),
    path("<int:pk>/excluir/", views.excluir, name="excluir"),
    path("<int:pk>/plano/", views.plano, name="plano"),
    path("<int:pk>/plano/modelo/", views.aplicar_modelo, name="aplicar_modelo"),
    path("<int:pk>/plano/<int:alt_pk>/escolher/", views.escolher, name="escolher"),
    path("<int:pk>/plano/<int:alt_pk>/editar/", views.alternativa_editar, name="alternativa_editar"),
    path("<int:pk>/plano/<int:alt_pk>/excluir/", views.alternativa_excluir, name="alternativa_excluir"),
    path("<int:pk>/plano/<int:alt_pk>/especie/", views.especie_form, name="especie_nova"),
    path("<int:pk>/plano/<int:alt_pk>/especie/<int:obj_pk>/", views.especie_form, name="especie_editar"),
    path("<int:pk>/custos/", views.custos, name="custos"),
    path("<int:pk>/custos/item/", views.custo_form, name="custo_novo"),
    path("<int:pk>/custos/item/<int:obj_pk>/", views.custo_form, name="custo_editar"),
    path("<int:pk>/receitas/item/", views.receita_form, name="receita_nova"),
    path("<int:pk>/receitas/item/<int:obj_pk>/", views.receita_form, name="receita_editar"),
    path("<int:pk>/financiar/", views.financiar, name="financiar"),
    path("<int:pk>/financiar/fonte/", views.fonte_form, name="fonte_nova"),
    path("<int:pk>/financiar/fonte/<int:obj_pk>/", views.fonte_form, name="fonte_editar"),
    path("<int:pk>/resumo/", views.resumo, name="resumo"),
    path("<int:pk>/resumo/pdf/", resumo_pdf, name="resumo_pdf"),
    path("<int:pk>/resumo/passo/", views.passo_form, name="passo_novo"),
    path("<int:pk>/resumo/passo/<int:obj_pk>/", views.passo_form, name="passo_editar"),
]
