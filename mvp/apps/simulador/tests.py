"""Testes do simulador: validações, cálculo, separação de fontes, empréstimo e percurso completo."""
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase

from apps.core.models import Perfil, Usuario

from . import calculo, catalogo
from .models import Alternativa, FonteRecurso, ItemCusto, ItemReceita, OportunidadeApoio, Simulacao

D = Decimal


class Base(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.dono = Usuario.objects.create_user("prod", password="restaura2026", perfil=Perfil.AGRICULTOR)
        cls.outro = Usuario.objects.create_user("outro", password="restaura2026", perfil=Perfil.AGRICULTOR)

    def sim(self, **kw):
        dados = dict(nome_area="Área teste", municipio="Cuiabá", uf="MT", bioma="CERRADO", area_total_ha=D("10"), area_recuperar_ha=D("2"),
                     atividade_atual="Horta", condicao_area="PASTAGEM", objetivo="RENDA", horizonte_anos=5, usuario=self.dono)
        dados.update(kw)
        return Simulacao.objects.create(**dados)

    def alt(self, s):
        a = Alternativa.objects.create(simulacao=s, nome="A", modelo="SAF")
        s.alternativa_escolhida = a
        s.save()
        return a

    def custo(self, a, valor, ini=0, fim=0, natureza="DESEMBOLSO"):
        return ItemCusto.objects.create(alternativa=a, categoria="OUTRO", descricao="c", quantidade=D("1"), unidade="un",
                                        preco_unitario=D(valor), ano_inicio=ini, ano_fim=fim, natureza=natureza)

    def receita(self, a, ini, plena, qtd, preco="10", custo="0", q_ini=None, fim=None):
        return ItemReceita.objects.create(alternativa=a, produto="p", unidade="kg", ano_inicio=ini, ano_plena=plena, ano_fim=fim,
                                          quantidade_plena=D(qtd), quantidade_inicial=D(q_ini if q_ini is not None else qtd),
                                          preco_unitario=D(preco), custo_unitario=D(custo))


class ValidacoesTest(Base):
    def test_area_a_recuperar_nao_passa_da_total(self):
        s = Simulacao(nome_area="x", municipio="x", uf="MT", area_total_ha=D("5"), area_recuperar_ha=D("6"), atividade_atual="x", condicao_area="OUTRA", objetivo="RENDA")
        with self.assertRaises(ValidationError):
            s.full_clean()

    def test_valores_invalidos(self):
        a = self.alt(self.sim())
        c = ItemCusto(alternativa=a, categoria="OUTRO", descricao="c", quantidade=D("-1"), unidade="un", preco_unitario=D("1"))
        with self.assertRaises(ValidationError):
            c.full_clean()
        c = ItemCusto(alternativa=a, categoria="OUTRO", descricao="c", quantidade=D("1"), unidade="un", preco_unitario=D("1"), ano_inicio=3, ano_fim=1)
        with self.assertRaises(ValidationError):
            c.full_clean()

    def test_periodos_de_receita_coerentes(self):
        a = self.alt(self.sim())
        r = ItemReceita(alternativa=a, produto="p", unidade="kg", ano_inicio=5, ano_plena=3, quantidade_plena=D("1"), quantidade_inicial=D("1"), preco_unitario=D("1"))
        with self.assertRaises(ValidationError):
            r.full_clean()

    def test_carencia_menor_que_prazo(self):
        f = FonteRecurso(simulacao=self.sim(), tipo="EMPRESTIMO", descricao="e", valor=D("100"), taxa_pct=D("1"), periodicidade="ANUAL",
                         prazo_periodos=3, carencia_periodos=3, sistema="SAC")
        with self.assertRaises(ValidationError):
            f.full_clean()

    def test_oportunidade_verificada_exige_fonte_e_data(self):
        o = OportunidadeApoio(categoria="PSA", nome="x", verificada=True)
        with self.assertRaises(ValidationError):
            o.full_clean()


class CalculoTest(Base):
    def test_receita_so_a_partir_do_ano_informado(self):
        s = self.sim()
        a = self.alt(s)
        self.receita(a, ini=3, plena=3, qtd="10")
        r = calculo.calcular(s)
        self.assertEqual([l["receita"] for l in r.linhas], [0, 0, 0, 100, 100, 100])

    def test_rampa_e_fim_da_producao(self):
        s = self.sim()
        a = self.alt(s)
        self.receita(a, ini=1, plena=3, qtd="30", q_ini="10", fim=4)
        r = calculo.calcular(s)
        self.assertEqual([l["receita"] for l in r.linhas], [0, 100, 200, 300, 300, 0])

    def test_horizonte_curto_avisa(self):
        s = self.sim(horizonte_anos=4)
        a = self.alt(s)
        self.receita(a, ini=6, plena=8, qtd="10")
        r = calculo.calcular(s)
        self.assertEqual(r.totais["receita"], 0)
        self.assertTrue(any("depois do horizonte" in t for _, t in r.avisos))

    def test_trabalho_familiar_fora_do_caixa(self):
        s = self.sim()
        a = self.alt(s)
        self.custo(a, "1000")
        self.custo(a, "500", natureza="TRABALHO_FAMILIAR")
        r = calculo.calcular(s)
        self.assertEqual(r.linhas[0]["custos"], 1000)
        self.assertEqual(r.linhas[0]["nao_monetario"], 500)
        self.assertEqual(r.indicadores["investimento_inicial"], 1000)

    def test_doacao_e_emprestimo_nao_sao_receita_nem_lucro(self):
        s = self.sim()
        a = self.alt(s)
        self.custo(a, "1000")
        FonteRecurso.objects.create(simulacao=s, tipo="APOIO", situacao="CONFIRMADO", descricao="doação", valor=D("5000"), ano=0)
        FonteRecurso.objects.create(simulacao=s, tipo="EMPRESTIMO", situacao="CONFIRMADO", descricao="emp", valor=D("3000"), ano=0,
                                    taxa_pct=D("10"), periodicidade="ANUAL", prazo_periodos=2, carencia_periodos=0, sistema="SAC")
        r = calculo.calcular(s)
        self.assertEqual(r.totais["receita"], 0)
        self.assertEqual(r.indicadores["acum_operacional_final"], -1000)
        self.assertIsNone(r.indicadores["ano_retorno"])
        self.assertTrue(any("não se paga" in t for _, t in r.avisos))
        self.assertEqual(r.totais["apoio"], 5000)
        self.assertEqual(r.totais["emprestimo"], 3000)
        self.assertEqual(r.totais["principal"], 3000)

    def test_pretendido_nao_entra_no_caixa(self):
        s = self.sim()
        a = self.alt(s)
        self.custo(a, "1000")
        FonteRecurso.objects.create(simulacao=s, tipo="APOIO", situacao="PRETENDIDO", descricao="talvez", valor=D("1000"), ano=0)
        r = calculo.calcular(s)
        self.assertEqual(r.indicadores["precisa_buscar"], 1000)
        self.assertEqual(r.linhas[0]["apoio"], 0)
        self.assertEqual(r.indicadores["saldo_final_com_pretendidos"], 0)

    def test_sem_dupla_contagem_de_aporte_anual(self):
        s = self.sim()
        a = self.alt(s)
        self.custo(a, "100", 0, 5)
        FonteRecurso.objects.create(simulacao=s, tipo="PROPRIO", situacao="CONFIRMADO", descricao="família", valor=D("100"), ano=0, repetir_ate_ano=5)
        r = calculo.calcular(s)
        self.assertEqual(r.totais["proprio"], 600)
        self.assertEqual(r.totais["custos"], 600)
        self.assertEqual(r.indicadores["precisa_buscar"], 0)

    def test_renda_da_atividade_atual_marcada(self):
        s = self.sim()
        self.alt(s)
        FonteRecurso.objects.create(simulacao=s, tipo="PROPRIO", situacao="CONFIRMADO", descricao="leite", valor=D("100"), ano=0, vem_da_atividade_atual=True)
        r = calculo.calcular(s)
        self.assertEqual(r.totais["proprio_atividade"], 100)
        self.assertEqual(r.totais["receita"], 0)

    def test_maior_falta_e_ano(self):
        s = self.sim()
        a = self.alt(s)
        self.custo(a, "1000")
        self.custo(a, "500", 1, 1)
        self.receita(a, ini=2, plena=2, qtd="100")
        r = calculo.calcular(s)
        self.assertEqual(r.indicadores["precisa_buscar"], 1500)
        self.assertEqual(r.indicadores["ano_maior_falta"], 1)
        self.assertEqual(r.indicadores["ano_retorno"], 3)

    def test_cenario_conservador_com_premissas_visiveis(self):
        s = self.sim(conservador_custos_pct=D("10"), conservador_receitas_pct=D("50"), conservador_atraso_anos=1)
        a = self.alt(s)
        self.custo(a, "1000")
        self.receita(a, ini=1, plena=1, qtd="100")
        ref = calculo.calcular(s, cenario="REFERENCIA")
        con = calculo.calcular(s, cenario="CONSERVADOR")
        self.assertEqual(con.linhas[0]["custos"], 1100)
        self.assertEqual(con.linhas[1]["receita"], 0)
        self.assertEqual(con.linhas[2]["receita"], 500)
        self.assertEqual(ref.linhas[1]["receita"], 1000)

    def test_recalculo_apos_alterar_premissa(self):
        s = self.sim()
        a = self.alt(s)
        c = self.custo(a, "1000")
        self.assertEqual(calculo.calcular(s).indicadores["investimento_inicial"], 1000)
        c.preco_unitario = D("2000")
        c.save()
        self.assertEqual(calculo.calcular(s).indicadores["investimento_inicial"], 2000)


class EmprestimoTest(Base):
    def fonte(self, **kw):
        dados = dict(simulacao=self.sim(), tipo="EMPRESTIMO", situacao="CONFIRMADO", descricao="e", valor=D("1200"), ano=0,
                     taxa_pct=D("10"), periodicidade="ANUAL", prazo_periodos=4, carencia_periodos=1, sistema="SAC")
        dados.update(kw)
        return FonteRecurso.objects.create(**dados)

    def test_sac_com_carencia(self):
        p = calculo.cronograma_emprestimo(self.fonte())
        self.assertEqual([x["amortizacao"] for x in p], [0, 400, 400, 400])
        self.assertEqual([x["juros"] for x in p], [120, 120, 80, 40])
        self.assertEqual(p[-1]["saldo"], 0)

    def test_price_parcelas_iguais(self):
        p = calculo.cronograma_emprestimo(self.fonte(sistema="PRICE", carencia_periodos=0, prazo_periodos=3))
        parcelas = {x["parcela"] for x in p[:-1]}
        self.assertEqual(len(parcelas), 1)
        self.assertAlmostEqual(float(sum(x["amortizacao"] for x in p)), 1200, places=1)

    def test_mensal_agrupa_por_ano(self):
        f = self.fonte(periodicidade="MENSAL", prazo_periodos=24, carencia_periodos=0, taxa_pct=D("1"))
        anos = {x["ano"] for x in calculo.cronograma_emprestimo(f)}
        self.assertEqual(anos, {0, 1})

    def test_sem_condicao_nao_inventa_parcela(self):
        f = self.fonte(taxa_pct=None)
        self.assertEqual(calculo.cronograma_emprestimo(f), [])
        r = calculo.calcular(f.simulacao)
        self.assertEqual(r.totais["emprestimo"], 0)
        self.assertTrue(any("faltam condições" in t for _, t in r.avisos))


class CatalogoTest(Base):
    def test_modelo_escala_pela_area_e_marca_demonstrativo(self):
        s = self.sim(area_recuperar_ha=D("4"), mao_obra_familiar="SIM")
        alt = catalogo.aplicar_modelo(s, "SAF_CERRADO")
        mudas = alt.custos.get(descricao__startswith="Mudas nativas")
        self.assertEqual(mudas.quantidade, 920)
        self.assertEqual(mudas.fonte, "DEMONSTRATIVO")
        self.assertTrue(alt.custos.filter(natureza="TRABALHO_FAMILIAR").exists())
        self.assertTrue(alt.custos.filter(categoria="CERCAMENTO").exists())
        self.assertTrue(all(r.ano_inicio >= 1 for r in alt.receitas.all()))

    def test_sem_mao_de_obra_vira_desembolso(self):
        s = self.sim(mao_obra_familiar="NAO")
        alt = catalogo.aplicar_modelo(s, "SAF_CERRADO")
        self.assertFalse(alt.custos.filter(natureza="TRABALHO_FAMILIAR").exists())

    def test_bioma_nao_sei_nao_e_deduzido(self):
        s = self.sim(bioma="NAO_SEI")
        self.assertTrue(all(compat is None for _, _, compat, _ in catalogo.modelos_sugeridos(s)))

    def test_compatibilidade_por_bioma(self):
        s = self.sim(bioma="AMAZONIA")
        compat = {k: c for k, _, c, _ in catalogo.modelos_sugeridos(s)}
        self.assertFalse(compat["SAF_CERRADO"])
        self.assertTrue(compat["SAF_AMAZONIA"])


class PercursoTest(Base):
    def test_percurso_completo_e_acesso(self):
        self.client.login(username="prod", password="restaura2026")
        r = self.client.post("/simulador/nova/", {
            "nome_area": "Sítio teste", "municipio": "Cuiabá", "uf": "mt", "bioma": "CERRADO", "area_total_ha": "20", "area_recuperar_ha": "3",
            "atividade_atual": "Gado de leite", "condicao_area": "PASTAGEM", "agua": "SIM", "mao_obra_familiar": "SIM", "objetivo": "RENDA",
        })
        s = Simulacao.objects.get(nome_area="Sítio teste")
        self.assertRedirects(r, f"/simulador/{s.pk}/plano/")
        self.assertEqual(s.uf, "MT")
        self.client.post(f"/simulador/{s.pk}/plano/modelo/", {"modelo": "SAF_CERRADO"})
        self.client.post(f"/simulador/{s.pk}/plano/modelo/", {"modelo": "RNA"})
        self.assertEqual(s.alternativas.count(), 2)
        for etapa in ("plano", "custos", "financiar", "resumo"):
            self.assertEqual(self.client.get(f"/simulador/{s.pk}/{etapa}/").status_code, 200, etapa)
        self.assertEqual(s.passos.count(), 3)
        self.client.post(f"/simulador/{s.pk}/financiar/fonte/", {"tipo": "APOIO", "situacao": "CONFIRMADO", "descricao": "Doação", "valor": "1000", "ano": "0"})
        self.assertEqual(s.fontes.count(), 1)
        pdf = self.client.get(f"/simulador/{s.pk}/resumo/pdf/")
        self.assertEqual(pdf["Content-Type"], "application/pdf")
        # mudar premissa preserva o trabalho
        self.client.post(f"/simulador/{s.pk}/custos/", {"horizonte_anos": "15", "cenario": "CONSERVADOR", "conservador_custos_pct": "20",
                                                        "conservador_receitas_pct": "30", "conservador_atraso_anos": "1"})
        s.refresh_from_db()
        self.assertEqual((s.horizonte_anos, s.alternativas.count(), s.fontes.count()), (15, 2, 1))
        # outro produtor não vê
        self.client.logout()
        self.client.login(username="outro", password="restaura2026")
        self.assertEqual(self.client.get(f"/simulador/{s.pk}/resumo/").status_code, 404)

    def test_area_invalida_no_formulario(self):
        self.client.login(username="prod", password="restaura2026")
        r = self.client.post("/simulador/nova/", {"nome_area": "x", "municipio": "x", "uf": "MT", "bioma": "NAO_SEI", "area_total_ha": "2",
                                                  "area_recuperar_ha": "3", "atividade_atual": "x", "condicao_area": "OUTRA", "agua": "NAO_SEI",
                                                  "mao_obra_familiar": "NAO_SEI", "objetivo": "RENDA"})
        self.assertEqual(r.status_code, 200)
        self.assertFalse(Simulacao.objects.filter(nome_area="x").exists())
