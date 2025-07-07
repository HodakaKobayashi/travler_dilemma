from otree.api import *


doc = """
Your app description
"""


class C(BaseConstants):
    NAME_IN_URL = 'questionnaire',
    PLAYERS_PER_GROUP = None,
    NUM_ROUNDS = 1,


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    q_gender = models.CharField(initial=None,
                                choices=['男性', '女性','回答しない'],
                                verbose_name='あなたの性別を教えてください',
                                widget=widgets.RadioSelect)

    q_age = models.CharField(initial=None,
                             verbose_name='あなたの年齢を教えてください',
                             choices=range(18, 45)
                             )
    q_area = models.CharField(initial=None,
                              choices=['北海道', '東北地方', '関東地方',
                                       '中部地方', '近畿地方', '中国地方',
                                       '四国地方', '九州地方'],
                              verbose_name='あなたの出身の地域を教えてください',
                              )
    q_tanmatsu = models.CharField(initial=None,
                                  choices={'パソコン',
                                           'タブレット',
                                           'スマートフォン',
                                           'その他'},
                                  verbose_name='回答端末を教えてください',
                                  widget=widgets.RadioSelect
                                  )

    q_seminar = models.CharField(initial=None,
                                  choices=('新関','大垣ゼミ','本領ゼミ',
                                           '茂見ゼミ','小橋ゼミ','和田ゼミ',
                                           '選択肢以外のゼミ','第２志望のゼミはない'),
                                   verbose_name = 'あなたの第２志望のゼミナールを教えてください'
                                  )

    q_thesis = models.CharField(initial=None,
                                verbose_name = '卒業論文執筆の希望を教えてください',
                                choices=[[True,'執筆する'],[False,'執筆しない']],
                                widget = widgets.RadioSelect)

# PAGES
class Page1(Page):
         form_model = 'player'
 #各フィールドはplayerクラスで定義されている
         form_fields = [
         'q_gender','q_age','q_area','q_tanmatsu','q_seminar','q_thesis'
      ]
    #質問項目は六つある

class ResultsWaitPage(WaitPage):
    pass



class Results(Page):
 pass


page_sequence = [Page1]
