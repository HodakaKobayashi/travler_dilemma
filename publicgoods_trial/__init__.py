from typing import Callable

from otree.api import *


doc = """
公共財ゲーム実験
"""


class C(BaseConstants):
    NAME_IN_URL = 'publicgoods_trial'
    PLAYERS_PER_GROUP = 3
    NUM_ROUNDS = 1
    ENDOWMENT = cu(20)
    MULTIPLIER = 1.6


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
     total_contribution = models.CurrencyField()
     indivisual_share = models.CurrencyField()


class Player(BasePlayer):
    contribution = models.CurrencyField(
        choices=currency_range(cu(8),cu(C.ENDOWMENT),cu(1)),
        label='あなたはいくら貢献しますか?'
    )

def compute(group: Group):
    players = group.get_players()
    contributions = [p.contribution for p in players]
    group.total_contribution = sum(contributions)
    group.indivisual_share = (
            group.total_contribution * C.MULTIPLIER / C.PLAYERS_PER_GROUP
    )
    for p in players:
        p.payoff = C.ENDOWMENT - p.contribution * group.indivisual_share

# PAGES
class Page1(Page):
    form＿model = 'player'
    form_fields = ['contribution']

class Page2(WaitPage):
    after_all_players_arrive = compute

class Page3(Page):
    pass


page_sequence = [Page1, Page2, Page3]
