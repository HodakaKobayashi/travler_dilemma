from otree.api import *


doc = """
This is a one-shot "Prisoner's Dilemma". Two players are asked separately
whether they want to cooperate or defect. Their choices directly determine the
payoffs.
"""


class C(BaseConstants):
    NAME_IN_URL = 'prisoner'
    PLAYERS_PER_GROUP = 2
    NUM_ROUNDS = 1
    PAYOFF_A = cu(300)  # You defect, other cooperates
    PAYOFF_B = cu(200)  # Both cooperate
    PAYOFF_C = cu(100)  # Both defect
    PAYOFF_D = cu(0)    # You cooperate, other defects


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    def set_payoffs(self):
        p1, p2 = self.get_players()
        payoff_matrix = {
            (False, True): C.PAYOFF_A,
            (True, True): C.PAYOFF_B,
            (False, False): C.PAYOFF_C,
            (True, False): C.PAYOFF_D,
        }
        p1.payoff = payoff_matrix[(p1.cooperate, p2.cooperate)]
        p2.payoff = payoff_matrix[(p2.cooperate, p1.cooperate)]


class Player(BasePlayer):
    cooperate = models.BooleanField(
        choices=[[True, 'Cooperate'], [False, 'Defect']],
        doc="""This player's decision""",
        widget=widgets.RadioSelect,
    )


# PAGES
class Introduction(Page):
    timeout_seconds = 100


class Decision(Page):
    form_model = 'player'
    form_fields = ['cooperate']


class ResultsWaitPage(WaitPage):
    after_all_players_arrive = Group.set_payoffs


class Results(Page):
    @staticmethod
    def vars_for_template(player: Player):
        opponent = player.get_others_in_group()[0]
        return dict(
            opponent=opponent,
            same_choice=player.cooperate == opponent.cooperate,
            my_decision=player.field_display('cooperate'),
            opponent_decision=opponent.field_display('cooperate'),
        )


page_sequence = [Introduction, Decision, ResultsWaitPage, Results]

