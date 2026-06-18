from otree.api import *


doc = """
Jogo de mercado agropecuário competitivo com 14 compradores e 6 vendedores.
"""


class C(BaseConstants):
    NAME_IN_URL = 'mercado'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 5


class Subsession(BaseSubsession):
    cenario = models.StringField()


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    papel = models.StringField()
    classe = models.StringField(blank=True)
    tipo_produtor = models.StringField(blank=True)

    orcamento = models.CurrencyField(initial=0)
    preco_maximo = models.CurrencyField(initial=0)
    necessidade = models.IntegerField(initial=0)

    estoque = models.IntegerField(initial=0)
    custo_unitario = models.CurrencyField(initial=0)
    preco_minimo = models.CurrencyField(initial=0)

    contraparte_1 = models.StringField(blank=True, label='Com quem negociou - negociação 1')
    contraparte_2 = models.StringField(blank=True, label='Com quem negociou - negociação 2')
    contraparte_3 = models.StringField(blank=True, label='Com quem negociou - negociação 3')

    quantidade_1 = models.IntegerField(min=0, initial=0, label='Quantidade - negociação 1')
    preco_1 = models.CurrencyField(min=0, initial=0, label='Preço unitário - negociação 1')

    quantidade_2 = models.IntegerField(min=0, initial=0, label='Quantidade - negociação 2')
    preco_2 = models.CurrencyField(min=0, initial=0, label='Preço unitário - negociação 2')

    quantidade_3 = models.IntegerField(min=0, initial=0, label='Quantidade - negociação 3')
    preco_3 = models.CurrencyField(min=0, initial=0, label='Preço unitário - negociação 3')

    quantidade_negociada = models.IntegerField(initial=0)
    preco_unitario = models.CurrencyField(initial=0)

    receita = models.CurrencyField(initial=0)
    custo_total = models.CurrencyField(initial=0)
    lucro = models.CurrencyField(initial=0)
    gasto = models.CurrencyField(initial=0)
    excedente_consumidor = models.CurrencyField(initial=0)

def creating_session(subsession):
    if subsession.round_number == 1:
        subsession.cenario = 'Rodada 1 - Mercado Base'
    elif subsession.round_number == 2:
        subsession.cenario = 'Rodada 2 - Aumento da Demanda'
    elif subsession.round_number == 3:
        subsession.cenario = 'Rodada 3 - Aumento da Oferta'
    elif subsession.round_number == 4:
        subsession.cenario = 'Rodada 4 - Evento Climático Adverso'
    elif subsession.round_number == 5:
        subsession.cenario = 'Rodada 5 - Política Pública'

    for p in subsession.get_players():
        idp = p.id_in_subsession

        if idp <= 10:
            p.papel = 'Comprador'

            if idp <= 3:
                p.classe = 'Classe A'
                p.orcamento = cu(120)
                p.preco_maximo = cu(18)
                p.necessidade = 4
            elif idp <= 7:
                p.classe = 'Classe B'
                p.orcamento = cu(90)
                p.preco_maximo = cu(14)
                p.necessidade = 3
            else:
                p.classe = 'Classe C'
                p.orcamento = cu(60)
                p.preco_maximo = cu(10)
                p.necessidade = 2

        else:
            p.papel = 'Vendedor'

            if idp <= 15:
                p.tipo_produtor = 'Tipo I - eficiente'
                p.estoque = 8
                p.custo_unitario = cu(5)
                p.preco_minimo = cu(6)
            else:
                p.tipo_produtor = 'Tipo II - menos eficiente'
                p.estoque = 6
                p.custo_unitario = cu(7)
                p.preco_minimo = cu(8)

        # Rodada 2 - Aumento da Demanda
        if subsession.round_number == 2:
            if p.papel == 'Comprador':
                if p.classe == 'Classe A':
                    p.orcamento = cu(150)
                    p.preco_maximo = cu(22)
                elif p.classe == 'Classe B':
                    p.orcamento = cu(110)
                    p.preco_maximo = cu(16)
                elif p.classe == 'Classe C':
                    p.preco_maximo = cu(12)

        # Rodada 3 - Aumento da Oferta
        if subsession.round_number == 3:
            if p.papel == 'Vendedor':
                if p.tipo_produtor == 'Tipo I - eficiente':
                    p.estoque = 12
                    p.custo_unitario = cu(4)
                    p.preco_minimo = cu(5)
                else:
                    p.estoque = 9
                    p.custo_unitario = cu(6)
                    p.preco_minimo = cu(7)

        # Rodada 4 - Evento Climático Adverso
        if subsession.round_number == 4:
            if p.papel == 'Comprador':
                if p.classe == 'Classe A':
                    p.necessidade = 3
                elif p.classe == 'Classe B':
                    p.orcamento = cu(80)
                    p.preco_maximo = cu(12)
                elif p.classe == 'Classe C':
                    p.orcamento = cu(45)
                    p.preco_maximo = cu(8)

            if p.papel == 'Vendedor':
                if p.tipo_produtor == 'Tipo I - eficiente':
                    p.estoque = 5
                    p.custo_unitario = cu(7)
                    p.preco_minimo = cu(8)
                else:
                    p.estoque = 4
                    p.custo_unitario = cu(9)
                    p.preco_minimo = cu(10)

        # Rodada 5 - Política Pública: Subsídio ao Produtor
        if subsession.round_number == 5:
            if p.papel == 'Vendedor':
                if p.tipo_produtor == 'Tipo I - eficiente':
                    p.estoque = 10
                    p.custo_unitario = cu(3)
                    p.preco_minimo = cu(4)
                else:
                    p.estoque = 8
                    p.custo_unitario = cu(5)
                    p.preco_minimo = cu(6)

class Introducao(Page):
    @staticmethod
    def vars_for_template(player):
        return dict(
            cenario=player.subsession.cenario,            
            papel=player.papel,
            classe=player.field_maybe_none('classe'),
            tipo_produtor=player.field_maybe_none('tipo_produtor'),
            rodada=player.round_number,
            orcamento=player.orcamento,
            preco_maximo=player.preco_maximo,
            necessidade=player.necessidade,
            estoque=player.estoque,
            custo_unitario=player.custo_unitario,
            preco_minimo=player.preco_minimo,
        )

class Negociacao(Page):
    form_model = 'player'
    form_fields = [
        'contraparte_1', 'quantidade_1', 'preco_1',
        'contraparte_2', 'quantidade_2', 'preco_2',
        'contraparte_3', 'quantidade_3', 'preco_3',
    ]

    @staticmethod
    def vars_for_template(player):
        players = player.subsession.get_players()

        if player.papel == 'Comprador':
            lista_contrapartes = [
                f"P{p.id_in_subsession} - Vendedor - {p.tipo_produtor}"
                for p in players
                if p.papel == 'Vendedor'
            ]
        else:
            lista_contrapartes = [
                f"P{p.id_in_subsession} - Comprador - {p.classe}"
                for p in players
                if p.papel == 'Comprador'
            ]

        return dict(lista_contrapartes=lista_contrapartes)

    @staticmethod
    def error_message(player, values):
        q1 = values['quantidade_1']
        q2 = values['quantidade_2']
        q3 = values['quantidade_3']

        p1 = values['preco_1']
        p2 = values['preco_2']
        p3 = values['preco_3']

        q_total = q1 + q2 + q3
        valor_total = q1 * p1 + q2 * p2 + q3 * p3

        if q_total == 0:
            return 'Registre pelo menos uma negociação com quantidade maior que zero.'

        if player.papel == 'Comprador':
            if valor_total > player.orcamento:
                return 'Compra inválida: o valor total excede seu orçamento disponível.'

            if q1 > 0 and p1 > player.preco_maximo:
                return 'Compra inválida: o preço da negociação 1 está acima do preço máximo aceitável.'
            if q2 > 0 and p2 > player.preco_maximo:
                return 'Compra inválida: o preço da negociação 2 está acima do preço máximo aceitável.'
            if q3 > 0 and p3 > player.preco_maximo:
                return 'Compra inválida: o preço da negociação 3 está acima do preço máximo aceitável.'

        if player.papel == 'Vendedor':
            if q_total > player.estoque:
                return 'Venda inválida: a quantidade total vendida excede seu estoque disponível.'

            if q1 > 0 and p1 < player.preco_minimo:
                return 'Venda inválida: o preço da negociação 1 está abaixo do preço mínimo aceitável.'
            if q2 > 0 and p2 < player.preco_minimo:
                return 'Venda inválida: o preço da negociação 2 está abaixo do preço mínimo aceitável.'
            if q3 > 0 and p3 < player.preco_minimo:
                return 'Venda inválida: o preço da negociação 3 está abaixo do preço mínimo aceitável.'

    @staticmethod
    def before_next_page(player, timeout_happened):
        q_total = player.quantidade_1 + player.quantidade_2 + player.quantidade_3

        valor_total = (
            player.quantidade_1 * player.preco_1 +
            player.quantidade_2 * player.preco_2 +
            player.quantidade_3 * player.preco_3
        )

        player.quantidade_negociada = q_total

        if q_total > 0:
            player.preco_unitario = valor_total / q_total
        else:
            player.preco_unitario = cu(0)

        if player.papel == 'Comprador':
            player.gasto = valor_total
            player.excedente_consumidor = max(
                cu(0),
                (player.preco_maximo * q_total) - valor_total
            )

        if player.papel == 'Vendedor':
            player.receita = valor_total
            player.custo_total = q_total * player.custo_unitario
            player.lucro = player.receita - player.custo_total

class Resultados(Page):
    @staticmethod
    def vars_for_template(player):
        players = player.subsession.get_players()

        jogadores_ativos = [
            p for p in players
            if (p.field_maybe_none('quantidade_negociada') or 0) > 0
        ]

        def extrair_id_contraparte(texto):
            if not texto:
                return None
            try:
                primeiro = texto.split()[0]  # Ex: P15
                return int(primeiro.replace('P', ''))
            except:
                return None

        compras = []
        vendas = []

        for p in jogadores_ativos:
            negociacoes = [
                (p.contraparte_1, p.quantidade_1, p.preco_1),
                (p.contraparte_2, p.quantidade_2, p.preco_2),
                (p.contraparte_3, p.quantidade_3, p.preco_3),
            ]

            for contraparte, quantidade, preco in negociacoes:
                if quantidade > 0:
                    id_contraparte = extrair_id_contraparte(contraparte)

                    if p.papel == 'Comprador':
                        compras.append(dict(
                            comprador=p.id_in_subsession,
                            vendedor=id_contraparte,
                            quantidade=quantidade,
                            preco=preco,
                        ))

                    if p.papel == 'Vendedor':
                        vendas.append(dict(
                            vendedor=p.id_in_subsession,
                            comprador=id_contraparte,
                            quantidade=quantidade,
                            preco=preco,
                        ))

        vendas_usadas = []
        conciliadas = []

        for compra in compras:
            for i, venda in enumerate(vendas):
                if i in vendas_usadas:
                    continue

                mesma_transacao = (
                    compra['comprador'] == venda['comprador']
                    and compra['vendedor'] == venda['vendedor']
                    and compra['quantidade'] == venda['quantidade']
                    and compra['preco'] == venda['preco']
                )

                if mesma_transacao:
                    conciliadas.append(compra)
                    vendas_usadas.append(i)
                    break

        quantidade_conciliada = sum([
            t['quantidade'] for t in conciliadas
        ])

        valor_conciliado = sum([
            t['quantidade'] * t['preco'] for t in conciliadas
        ])

        preco_medio_conciliado = (
            valor_conciliado / quantidade_conciliada
            if quantidade_conciliada > 0 else cu(0)
        )

        quantidade_total = sum([
            p.field_maybe_none('quantidade_negociada') or 0
            for p in jogadores_ativos
        ])

        valor_total = sum([
            (p.field_maybe_none('quantidade_negociada') or 0) *
            (p.field_maybe_none('preco_unitario') or 0)
            for p in jogadores_ativos
        ])

        preco_medio = valor_total / quantidade_total if quantidade_total > 0 else cu(0)

        compradores_ativos_lista = [
            p for p in jogadores_ativos
            if p.papel == 'Comprador'
        ]

        vendedores_ativos_lista = [
            p for p in jogadores_ativos
            if p.papel == 'Vendedor'
        ]

        quantidade_comprada = sum([
            p.field_maybe_none('quantidade_negociada') or 0
            for p in compradores_ativos_lista
        ])

        quantidade_vendida = sum([
            p.field_maybe_none('quantidade_negociada') or 0
            for p in vendedores_ativos_lista
        ])

        valor_comprado = sum([
            (p.field_maybe_none('quantidade_negociada') or 0) *
            (p.field_maybe_none('preco_unitario') or 0)
            for p in compradores_ativos_lista
        ])

        valor_vendido = sum([
            (p.field_maybe_none('quantidade_negociada') or 0) *
            (p.field_maybe_none('preco_unitario') or 0)
            for p in vendedores_ativos_lista
        ])

        preco_medio_compradores = (
            valor_comprado / quantidade_comprada
            if quantidade_comprada > 0 else cu(0)
        )

        preco_medio_vendedores = (
            valor_vendido / quantidade_vendida
            if quantidade_vendida > 0 else cu(0)
        )

        return dict(
            quantidade_total=quantidade_total,
            valor_total=valor_total,
            preco_medio=preco_medio,

            total_previstos=len(players),
            total_ativos=len(jogadores_ativos),
            total_inativos=len(players) - len(jogadores_ativos),

            compradores_ativos=len(compradores_ativos_lista),
            vendedores_ativos=len(vendedores_ativos_lista),

            quantidade_comprada=quantidade_comprada,
            quantidade_vendida=quantidade_vendida,

            valor_comprado=valor_comprado,
            valor_vendido=valor_vendido,

            preco_medio_compradores=preco_medio_compradores,
            preco_medio_vendedores=preco_medio_vendedores,

            diferenca_quantidade=quantidade_comprada - quantidade_vendida,

            total_compras_registradas=len(compras),
            total_vendas_registradas=len(vendas),
            total_transacoes_conciliadas=len(conciliadas),
            quantidade_conciliada=quantidade_conciliada,
            valor_conciliado=valor_conciliado,
            preco_medio_conciliado=preco_medio_conciliado,
        )

class Historico(Page):
    @staticmethod
    def is_displayed(player):
        return player.round_number == C.NUM_ROUNDS

    @staticmethod
    def vars_for_template(player):
        linhas = []
        tabela_demanda = []
        tabela_oferta = []

        for r in range(1, C.NUM_ROUNDS + 1):
            p = player.in_round(r)
            players = p.subsession.get_players()

            jogadores_ativos = [
                x for x in players
                if (x.field_maybe_none('quantidade_negociada') or 0) > 0
            ]

            def extrair_id_contraparte(texto):
                if not texto:
                    return None
                try:
                    primeiro = texto.split()[0]
                    return int(primeiro.replace('P', ''))
                except:
                    return None

            compras = []
            vendas = []

            for x in jogadores_ativos:
                negociacoes = [
                     (x.contraparte_1, x.quantidade_1, x.preco_1),
                     (x.contraparte_2, x.quantidade_2, x.preco_2),
                     (x.contraparte_3, x.quantidade_3, x.preco_3),
                ]

                for contraparte, quantidade, preco in negociacoes:
                    if quantidade > 0:
                        id_contraparte = extrair_id_contraparte(contraparte)

                        if x.papel == 'Comprador':
                            compras.append(dict(
                                comprador=x.id_in_subsession,
                                vendedor=id_contraparte,
                                quantidade=quantidade,
                                preco=preco,
                            ))

                        if x.papel == 'Vendedor':
                            vendas.append(dict(
                                vendedor=x.id_in_subsession,
                                comprador=id_contraparte,
                                quantidade=quantidade,
                                preco=preco,
                            ))

            vendas_usadas = []
            conciliadas = []

            for compra in compras:
                for i, venda in enumerate(vendas):
                    if i in vendas_usadas:
                        continue

                    mesma_transacao = (
                        compra['comprador'] == venda['comprador']
                        and compra['vendedor'] == venda['vendedor']
                        and compra['quantidade'] == venda['quantidade']
                        and compra['preco'] == venda['preco']
                    )

                    if mesma_transacao:
                        conciliadas.append(compra)
                        vendas_usadas.append(i)
                        break

            quantidade_total = sum([
                t['quantidade']
                for t in conciliadas
            ])

            valor_total = sum([
                t['quantidade'] * t['preco']
                for t in conciliadas
            ])

            preco_medio = valor_total / quantidade_total if quantidade_total > 0 else cu(0)

            linhas.append(dict(
                rodada=r,
                cenario=p.subsession.cenario,
                participantes_ativos=len(jogadores_ativos),
                quantidade_total=quantidade_total,
                valor_total=valor_total,
                preco_medio=preco_medio,
            ))

        return dict(linhas=linhas)

class RelatorioFinal(Page):
    @staticmethod
    def is_displayed(player):
        return player.round_number == C.NUM_ROUNDS

    @staticmethod
    def vars_for_template(player):
        linhas = []
        tabela_demanda = []
        tabela_oferta = []
        curvas_por_rodada = []

        for r in range(1, C.NUM_ROUNDS + 1):
            p = player.in_round(r)
            players = p.subsession.get_players()

            compradores = [x for x in players if x.papel == 'Comprador']
            vendedores = [x for x in players if x.papel == 'Vendedor']

            demanda_potencial = sorted(
                [(x.preco_maximo, x.necessidade) for x in compradores],
                key=lambda x: x[0],
                reverse=True
            )

            oferta_potencial = sorted(
                [(x.preco_minimo, x.estoque) for x in vendedores],
                key=lambda x: x[0]
            )

            demanda_acumulada = []
            qtd_acumulada_demanda = 0

            for preco, quantidade in demanda_potencial:
                qtd_acumulada_demanda += quantidade

                demanda_acumulada.append(dict(
                    rodada=r,
                    preco=preco,
                    quantidade_acumulada=qtd_acumulada_demanda,
                ))


            oferta_acumulada = []
            qtd_acumulada_oferta = 0

            for preco, quantidade in oferta_potencial:
                qtd_acumulada_oferta += quantidade

                oferta_acumulada.append(dict(
                    rodada=r,
                    preco=preco,
                    quantidade_acumulada=qtd_acumulada_oferta,
                ))

            tabela_demanda.extend(demanda_acumulada)
            tabela_oferta.extend(oferta_acumulada)

            qtd_demanda_acumulada = 0
            preco_equilibrio = cu(0)
            quantidade_equilibrio = 0

            for preco_d, qtd_d in demanda_potencial:
                qtd_demanda_acumulada += qtd_d

                qtd_oferta_acumulada = sum([
                    qtd_o for preco_o, qtd_o in oferta_potencial
                    if preco_o <= preco_d
                ])

                if qtd_oferta_acumulada > 0:
                    quantidade_equilibrio = min(qtd_demanda_acumulada, qtd_oferta_acumulada)
                    preco_equilibrio = preco_d

            curvas_por_rodada.append(dict(
                rodada=r,
                cenario=p.subsession.cenario,
                demanda=demanda_acumulada,
                oferta=oferta_acumulada,
                preco_equilibrio=preco_equilibrio,
                quantidade_equilibrio=quantidade_equilibrio,
            ))

            jogadores_ativos = [
                x for x in players
                if (x.field_maybe_none('quantidade_negociada') or 0) > 0
            ]

            def extrair_id_contraparte(texto):
                if not texto:
                    return None
                try:
                    primeiro = texto.split()[0]
                    return int(primeiro.replace('P', ''))
                except:
                    return None

            compras = []
            vendas = []

            for x in jogadores_ativos:
                negociacoes = [
                    (x.contraparte_1, x.quantidade_1, x.preco_1),
                    (x.contraparte_2, x.quantidade_2, x.preco_2),
                    (x.contraparte_3, x.quantidade_3, x.preco_3),
                ]

                for contraparte, quantidade, preco in negociacoes:
                    if quantidade > 0:
                        id_contraparte = extrair_id_contraparte(contraparte)

                        if x.papel == 'Comprador':
                            compras.append(dict(
                                comprador=x.id_in_subsession,
                                vendedor=id_contraparte,
                                quantidade=quantidade,
                                preco=preco,
                            ))

                        if x.papel == 'Vendedor':
                            vendas.append(dict(
                                vendedor=x.id_in_subsession,
                                comprador=id_contraparte,
                                quantidade=quantidade,
                                preco=preco,
                        ))

            vendas_usadas = []
            conciliadas = []

            for compra in compras:
                for i, venda in enumerate(vendas):
                    if i in vendas_usadas:
                        continue

                    mesma_transacao = (
                        compra['comprador'] == venda['comprador']
                        and compra['vendedor'] == venda['vendedor']
                        and compra['quantidade'] == venda['quantidade']
                        and compra['preco'] == venda['preco']
                    )

                    if mesma_transacao:
                        conciliadas.append(compra)
                        vendas_usadas.append(i)
                        break

            quantidade_observada = sum([
                t['quantidade']
                for t in conciliadas
            ])

            valor_observado = sum([
                t['quantidade'] * t['preco']
                for t in conciliadas
            ])

            preco_observado = (
                valor_observado / quantidade_observada
                if quantidade_observada > 0 else cu(0)
            )

            linhas.append(dict(
                rodada=r,
                cenario=p.subsession.cenario,
                preco_equilibrio=preco_equilibrio,
                quantidade_equilibrio=quantidade_equilibrio,
                preco_observado=preco_observado,
                quantidade_observada=quantidade_observada,
                valor_observado=valor_observado,
            ))

        players_finais = player.subsession.get_players()

        ranking_compradores = []
        ranking_vendedores = []

        for p in players_finais:
            if p.papel == 'Comprador':
                pontuacao = sum([
                    x.field_maybe_none('excedente_consumidor') or cu(0)
                    for x in p.in_all_rounds()
                ])

                ranking_compradores.append(dict(
                    participante=f"P{p.id_in_subsession}",
                    classe=p.field_maybe_none('classe'),
                    pontuacao=pontuacao,
                ))

            if p.papel == 'Vendedor':
                pontuacao = sum([
                    x.field_maybe_none('lucro') or cu(0)
                    for x in p.in_all_rounds()
                ])

                ranking_vendedores.append(dict(
                    participante=f"P{p.id_in_subsession}",
                    tipo=p.field_maybe_none('tipo_produtor'),
                    pontuacao=pontuacao,
                ))

        ranking_compradores = sorted(
            ranking_compradores,
            key=lambda x: x['pontuacao'],
            reverse=True
        )

        ranking_vendedores = sorted(
            ranking_vendedores,
            key=lambda x: x['pontuacao'],
            reverse=True
        )

        max_preco = max([
            float(linha['preco_observado'])
            for linha in linhas
        ]) if linhas else 1

        max_quantidade = max([
           linha['quantidade_observada']
           for linha in linhas
        ]) if linhas else 1

        max_pontuacao_compradores = max([
           float(x['pontuacao'])
           for x in ranking_compradores
        ]) if ranking_compradores else 1

        max_pontuacao_vendedores = max([
           float(x['pontuacao'])
           for x in ranking_vendedores
        ]) if ranking_vendedores else 1

        max_preco_observado = max([
            float(linha['preco_observado'])
            for linha in linhas
        ]) if linhas else 1

        max_quantidade_observada = max([
            linha['quantidade_observada']
            for linha in linhas
        ]) if linhas else 1

        max_pontuacao_compradores = max([
            float(x['pontuacao'])
            for x in ranking_compradores
        ]) if ranking_compradores else 1

        max_pontuacao_vendedores = max([
            float(x['pontuacao'])
            for x in ranking_vendedores
        ]) if ranking_vendedores else 1

        max_quantidade_curvas = max(
            [item['quantidade_acumulada'] for item in tabela_demanda + tabela_oferta]
        ) if (tabela_demanda or tabela_oferta) else 1

        max_preco_curvas = max(
            [float(item['preco']) for item in tabela_demanda + tabela_oferta]
        ) if (tabela_demanda or tabela_oferta) else 1

        return dict(
            linhas=linhas,
            ranking_compradores=ranking_compradores,
            ranking_vendedores=ranking_vendedores,
            tabela_demanda=tabela_demanda,
            tabela_oferta=tabela_oferta,
            max_preco=max_preco,
            max_quantidade=max_quantidade,
            max_preco_observado=max_preco_observado,
            max_quantidade_observada=max_quantidade_observada,
            max_pontuacao_compradores=max_pontuacao_compradores,
            max_pontuacao_vendedores=max_pontuacao_vendedores,
            max_quantidade_curvas=max_quantidade_curvas,
            max_preco_curvas=max_preco_curvas,
            curvas_por_rodada=curvas_por_rodada,
        )

def custom_export(players):
    yield [
        'rodada',
        'participante',
        'papel',
        'classe',
        'tipo_produtor',
        'contraparte_1',
        'quantidade_1',
        'preco_1',
        'contraparte_2',
        'quantidade_2',
        'preco_2',
        'contraparte_3',
        'quantidade_3',
        'preco_3',
        'quantidade_total',
        'preco_medio',
        'gasto',
        'excedente_consumidor',
        'receita',
        'custo_total',
        'lucro',
    ]

    for p in players:
        yield [
            p.round_number,
            p.id_in_subsession,
            p.papel,
            p.field_maybe_none('classe'),
            p.field_maybe_none('tipo_produtor'),
            p.field_maybe_none('contraparte_1'),
            p.field_maybe_none('quantidade_1') or 0,
            p.field_maybe_none('preco_1') or cu(0),
            p.field_maybe_none('contraparte_2'),
            p.field_maybe_none('quantidade_2') or 0,
            p.field_maybe_none('preco_2') or cu(0),
            p.field_maybe_none('contraparte_3'),
            p.field_maybe_none('quantidade_3') or 0,
            p.field_maybe_none('preco_3') or cu(0),
            p.field_maybe_none('quantidade_negociada') or 0,
            p.field_maybe_none('preco_unitario') or cu(0),
            p.field_maybe_none('gasto') or cu(0),
            p.field_maybe_none('excedente_consumidor') or cu(0),
            p.field_maybe_none('receita') or cu(0),
            p.field_maybe_none('custo_total') or cu(0),
            p.field_maybe_none('lucro') or cu(0),
        ]

page_sequence = [Introducao, Negociacao, Resultados, Historico, RelatorioFinal]