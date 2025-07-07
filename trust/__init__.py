from otree.api import *


doc = """
これは、プレイヤー1が送金した額が3倍になり、プレイヤー2がその一部を返金する、2人用の信頼ゲームです。
信頼ゲームは、Berg, Dickhaut, and McCabe (1995) によって提案されました。
"""


class C(BaseConstants):
    NAME_IN_URL = 'trust'
    PLAYERS_PER_GROUP = 2
    NUM_ROUNDS = 1
    ENDOWMENT = cu(100)
    MULTIPLIER = 3


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    sent_amount = models.CurrencyField(
        min=0,
        max=C.ENDOWMENT,
        doc="プレイヤー1が送る金額（0～100）",
        label="0～100の金額を入力してください：",
    )
    sent_back_amount = models.CurrencyField(
        min=cu(0),
        doc="プレイヤー2が返す金額",
    )

    def sent_back_amount_max(self):
        return self.sent_amount * C.MULTIPLIER


class Player(BasePlayer):
    pass


# 関数：支払いを設定
def set_payoffs(group: Group):
    p1 = group.get_player_by_id(1)
    p2 = group.get_player_by_id(2)

    tripled_amount = group.sent_amount * C.MULTIPLIER
    p1.payoff = C.ENDOWMENT - group.sent_amount + group.sent_back_amount
    p2.payoff = tripled_amount - group.sent_back_amount


# ページ構成
class Introduction(Page):
    pass


class Send(Page):
    form_model = 'group'
    form_fields = ['sent_amount']

    @staticmethod
    def is_displayed(player: Player):
        return player.id_in_group == 1


class SendBackWaitPage(WaitPage):
    pass


class SendBack(Page):
    form_model = 'group'
    form_fields = ['sent_back_amount']

    @staticmethod
    def is_displayed(player: Player):
        return player.id_in_group == 2

    @staticmethod
    def vars_for_template(player: Player):
        group = player.group
        tripled_amount = group.sent_amount * C.MULTIPLIER
        return dict(tripled_amount=tripled_amount)

    @staticmethod
    def error_message(player, values):
        max_amount = player.group.sent_amount * C.MULTIPLIER
        if values['sent_back_amount'] > max_amount:
            return f"返金額は {max_amount} 以下である必要があります。"


class ResultsWaitPage(WaitPage):
    after_all_players_arrive = set_payoffs


class Results(Page):
    @staticmethod
    def vars_for_template(player: Player):
        group = player.group
        return dict(
            tripled_amount=group.sent_amount * C.MULTIPLIER,
            player_payoff=player.payoff
        )


page_sequence = [
    Introduction,
    Send,
    SendBackWaitPage,
    SendBack,
    ResultsWaitPage,
    Results,
]
