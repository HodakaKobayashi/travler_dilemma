from otree.api import *

doc = """
Traveler's Dilemma (Basu 1994; Capra et al. 1999). 
This version allows different R (penalty/bonus) values via session.config 
so you can run a low-R and high-R condition with the same app.
"""

# ================================================
# 定数定義
# ================================================
class C(BaseConstants):
    NAME_IN_URL = 'traveler_dilemma_mod'
    PLAYERS_PER_GROUP = 2
    NUM_ROUNDS = 6   # 実験では6ラウンド想定。settings.pyのroundsでも上書き可。

    DEFAULT_R = cu(10)
    DEFAULT_MIN = cu(80)
    DEFAULT_MAX = cu(200)


# ================================================
# モデル定義
# ================================================
class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    lower_claim = models.CurrencyField()


class Player(BasePlayer):
    claim = models.CurrencyField(
        min=cu(0),
        max=cu(10000),
        label='How much will you claim for your antique?',
    )
    adjustment = models.CurrencyField()


# ================================================
# 関数
# ================================================
def cfg(obj):
    """session.configから設定値を取得"""
    s = obj.session
    return dict(
        R=s.config.get('R', C.DEFAULT_R),
        L=s.config.get('L', C.DEFAULT_MIN),
        H=s.config.get('H', C.DEFAULT_MAX),
        rounds=s.config.get('rounds', C.NUM_ROUNDS),
    )


def creating_session(subsession: Subsession):
    # Round1 でランダムにペアを組み、以降は固定
    if subsession.round_number == 1:
        subsession.group_randomly()
    else:
        subsession.group_like_round(1)


def set_payoffs(group: Group):
    p1, p2 = group.get_players()
    conf = cfg(group)
    R = conf['R']

    x, y = p1.claim, p2.claim
    if x == y:
        group.lower_claim = x
        for p in [p1, p2]:
            p.payoff = group.lower_claim
            p.adjustment = cu(0)
    else:
        if x < y:
            winner, loser = p1, p2
        else:
            winner, loser = p2, p1
        group.lower_claim = winner.claim
        winner.adjustment = R
        loser.adjustment = -R
        winner.payoff = group.lower_claim + winner.adjustment
        loser.payoff = group.lower_claim + loser.adjustment


def other_player(player: Player):
    return player.get_others_in_group()[0]


# ================================================
# ページ定義
# ================================================
class Introduction(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        conf = cfg(player)
        base = cu(150)  # 例として固定
        R = conf['R']
        return dict(
            min_amount=conf['L'],
            max_amount=conf['H'],
            adjustment=R,
            rounds=conf['rounds'],
            example_base=base,
            example_plus=base + R,
            example_minus=base - R,
        )


class Claim(Page):
    form_model = 'player'
    form_fields = ['claim']

    @staticmethod
    def vars_for_template(player: Player):
        conf = cfg(player)
        return dict(L=conf['L'], H=conf['H'], R=conf['R'])

    @staticmethod
    def error_message(player: Player, values):
        conf = cfg(player)
        L, H = conf['L'], conf['H']
        v = values.get('claim')
        if v is None:
            return 'Please enter a value.'
        if v < L or v > H:
            return f'Please enter a value between {L} and {H}.'

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number <= cfg(player)['rounds']


class ResultsWaitPage(WaitPage):
    after_all_players_arrive = set_payoffs

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number <= cfg(player)['rounds']


class Results(Page):
    @staticmethod
    def vars_for_template(player: Player):
        opponent = other_player(player)
        conf = cfg(player)
        return dict(
            my_claim=player.claim,
            other_player_claim=opponent.claim,
            adjustment=player.adjustment,
            payoff=player.payoff,
            lower_claim=player.group.lower_claim,
            R=conf['R'],
        )

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number <= cfg(player)['rounds']


page_sequence = [Introduction, Claim, ResultsWaitPage, Results]