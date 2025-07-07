from otree.api import *

doc = """
アビンク再実験: 最後通牒ゲームの公平性と懲罰行動
"""

class Constants(BaseConstants):
    name_in_url = 'abbink_trial2'
    players_per_group = 2
    num_rounds = 6
    endowment = 10
    fair_offer = 5
    unfair_offer = 2

class Subsession(BaseSubsession):
     pass

def  creating_session(subsession: Subsession):
     subsession.group_randomly(fixed_id_in_group=True)


class Group(BaseGroup):
    offer = models.IntegerField(
        choices=[
            [Constants.unfair_offer, f'{Constants.unfair_offer}'],
            [Constants.fair_offer, f'{Constants.fair_offer}'],
        ],
        label="応答者に何ポイントを配分しますか？"
    )
    decision = models.StringField(
        choices=[['accept', '受け入れる'], ['reject', '拒否する']],
        widget=widgets.RadioSelect,
        label="あなたは提案を受け入れますか？"
    )
    game_type = models.StringField()

    def set_game_type(self):
        if self.round_number <= 3:
            self.game_type = 'base_game'
        else:
            self.game_type = 'no_punishment_game'

    def set_payoffs(self):
        p1 = self.get_player_by_id(1)
        p2 = self.get_player_by_id(2)
        if self.decision == 'accept':
            p1.payoff = Constants.endowment - self.offer
            p2.payoff = self.offer
        else:
            if self.game_type == 'base_game':
                p1.payoff = 0
                p2.payoff = 0
            else:
                p1.payoff = Constants.endowment
                p2.payoff = 0

class Player(BasePlayer):
        player_name = models.StringField(
            label="あなたの名前を入力してください")

# 各ページでgame_typeを必ずセット
class PlayerName(Page):
    form_model = 'player'
    form_fields = ['player_name']

    def is_displayed(self):
        return self.round_number == 1  # 最初のラウンドのみ表示

class Introduction(Page):
    def is_displayed(self):
        return self.round_number == 1

class ProposerOffer(Page):
    form_model = 'group'
    form_fields = ['offer']
    def is_displayed(self):
        return self.id_in_group == 1
    def vars_for_template(self):
        self.group.set_game_type()

class OfferWaitPage(WaitPage):
    wait_for_all_groups = False
    def is_displayed(self):
        # 提案者の後、応答者の前で表示
        return True



class ResponderDecision(Page):
    form_model = 'group'
    form_fields = ['decision']
    def is_displayed(self):
        return self.id_in_group == 2
    def vars_for_template(self):
        self.group.set_game_type()
        game_type = self.group.game_type or 'base_game'
        if game_type == 'base_game':
            info_text = "このラウンドは<strong>基本ゲーム</strong>です。提案を拒否した場合、あなたも相手も<strong>0ポイント</strong>になります。"
        else:
            info_text = "このラウンドは<strong>罰なしゲーム</strong>です。提案を拒否した場合、あなたは0ポイント、相手は<strong>10ポイント</strong>を獲得します。"
        offer_amount = self.group.field_maybe_none('offer')
        if offer_amount is None:
            offer_amount = ''
        return {
            'offer_amount': offer_amount,
            'info_text': info_text,
        }

class ResultsWaitPage(WaitPage):
    def after_all_players_arrive(self):
        self.group.set_game_type()
        self.group.set_payoffs()


class Results(Page):
    def vars_for_template(self):
        self.group.set_game_type()
        p1 = self.group.get_player_by_id(1)
        p2 = self.group.get_player_by_id(2)
        game_type = self.group.game_type or 'base_game'
        decision = self.group.field_maybe_none('decision')
        if decision == 'accept':
            proposer_message = f"応答者は提案を受け入れました。あなたの利得は {p1.payoff} です。"
            responder_message = f"あなたは提案を受け入れました。あなたの利得は {p2.payoff} です。"
        elif decision == 'reject':
            if game_type == 'no_punishment_game':
                proposer_message = "あなたの提案は拒否されました。"
                responder_message = f"あなたは提案を拒否しました。あなたは {p2.payoff} 、相手は {p1.payoff} を獲得しました。"
            else:
                proposer_message = f"あなたの提案は拒否されました。あなたの利得は {p1.payoff} です。"
                responder_message = f"あなたは提案を拒否しました。あなたの利得は {p2.payoff} です。"
        else:
            proposer_message = ""
            responder_message = ""

        next_round = self.subsession.round_number + 1

        return {
            'proposer_message': proposer_message,
            'responder_message': responder_message,
            'is_proposer': self.id_in_group == 1,
            'player_payoff': self.payoff,
            'decision': decision,
            'game_type': game_type,
            'next_round': next_round,
        }

class FinalResults(Page):
    def is_displayed(self):
        return self.round_number == Constants.num_rounds
    def vars_for_template(self):
        total_payoff = sum([p.payoff for p in self.in_all_rounds()])
        return {'total_payoff': total_payoff}

page_sequence = [
    PlayerName,
    Introduction,
    ProposerOffer,
    OfferWaitPage,
    ResponderDecision,
    ResultsWaitPage,
    Results,
    FinalResults
]

