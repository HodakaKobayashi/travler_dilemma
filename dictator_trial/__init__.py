from otree.api import *

from publicgoods_trial import compute

doc = """
Your app description
"""


class C(BaseConstants):
    NAME_IN_URL = 'dictator_trial'
    PLAYERS_PER_GROUP = 2
    #2人プレイヤー
    NUM_ROUNDS = 1
    #１期のみ
    ENDOWMENT = cu(10)
    #プレイヤー１の初期保有額は10ポイント


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    proposal = models.CurrencyField(
        choices = currency_range(cu(0),C.ENDOWMENT,cu(1)),
        label = 'プレイヤー２にいくら渡しますか？',
    )
    #プレイヤー１は配分額を決定する

    pass


class Player(BasePlayer):
 def compute(group:Group):
     p1 = group.get_player_by_id(1)
     #プレイヤー１の情報を取得
     p2 = group.get_player_by_id(2)
     #プレイヤー２の情報を取得
     p1.payoff = C.ENDOWMENT-group.proposal
     #プレイヤー１の利得は初期保有額からプレイヤー２への配分額を引いたもの
     p2.payoff = group.proposal
#プレイヤー２の利得はプレイヤー２への分配額
pass


# PAGES
class Page1(Page):
    pass

class Page2(Page):
    form_model = 'group'
    form_fields = ['proposal']

    @staticmethod
    def is_displayed(player: Player):
        return player.id_in_group == 1
        #プレイヤー１にのみ分配額を入力する画面を表示する

class page3(WaitPage):
   after_all_players_arrive = compute
#プレイヤー１とプレイヤー２が
#ともにPage3に到達したあとにcompute関数を実行する


class Page4(Page):
    pass


page_sequence = [Page1,Page2,page3,Page4]
