from os import environ

SESSION_CONFIGS = [
    dict(
        name='questionaire',
        display_name = "はじめてのアンケート",
        num_demo_participants = 1,
        app_sequence = ['questionnaire']
    ),
    dict(
        name='PG3',
        display_name="はじめての公共財ゲーム",
        num_demo_participants=3,
        app_sequence = ['publicgoods_trial']
    ),
dict(
    name='traveler_lowR',
    display_name="Traveler's Dilemma (Low R)",
    app_sequence=['traveler_dilemma_mod'],
    num_demo_participants=2,
    R=10,      # ← cu() を削除
    L=80,
    H=200,
    rounds=6,
),

dict(
    name='traveler_highR',
    display_name="Traveler's Dilemma (High R)",
    app_sequence=['traveler_dilemma_mod'],
    num_demo_participants=2,
    R=80,      # ← ここも整数だけでOK
    L=80,
    H=200,
    rounds=6,
),
    dict(
        name='DG',
        display_name="はじめての独裁者ゲーム",
        num_demo_participants=2,
        app_sequence = ['dictator_trial']
   ),
   dict(
        name ='guess_two_thirds',
        display_name ="Guess 2/3 of the Average",
        app_sequence=['guess_two_thirds', 'payment_info'],
        num_demo_participants=3,
   ),
    dict(
        name='Abbink_ultimum',
        display_name="アビンク再実験: 最後通牒ゲームの公平性と懲罰行動",
        num_demo_participants=6,
        app_sequence=['Abbink_ultimum'],
        num_rounds = 6
    ),
dict(
        name='traveler_dilemma',
        display_name="Kaushik Basu's famous traveler's dilemma",
        num_demo_participants=2,
        app_sequence=['traveler_dilemma'],
    ),

   dict(
        name='survey', isplay_name="Survey",app_sequence=['survey', 'payment_info'], num_demo_participants=1,
    ),
   dict(
        name='prisoner',display_name="Prisoner's Dilemma",app_sequence=['prisoner'],num_demo_participants=2,
    ),
   dict(name='prisoner_JA',display_name="囚人のジレンマ",app_sequence=['prisoner'],num_demo_participants=2,
    ),
]

# if you set a property in SESSION_CONFIG_DEFAULTS, it will be inherited by all configs
# in SESSION_CONFIGS, except those that explicitly override it.
# the session config can be accessed from methods in your apps as self.session.config,
# e.g. self.session.config['participation_fee']

SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=1.00, participation_fee=0.00, doc="")

PARTICIPANT_FIELDS = []
SESSION_FIELDS = []

# ISO-639 code
# for example: de, fr, ja, ko, zh-hans
LANGUAGE_CODE = 'ja'

# e.g. EUR, GBP, CNY, JPY
REAL_WORLD_CURRENCY_CODE = 'USD'
USE_POINTS = True

ROOMS = [
    dict(
        name='econ101',
        display_name='Econ 101 class',
        participant_label_file='_rooms/econ101.txt',
    ),
    dict(name='live_demo', display_name='Room for live demo (no participant labels)'),
]

ADMIN_USERNAME = 'admin'
# for security, best to set admin password in an environment variable
ADMIN_PASSWORD = environ.get('OTREE_ADMIN_PASSWORD')

DEMO_PAGE_INTRO_HTML = """
Here are some oTree games.
"""


SECRET_KEY = '9427021148291'

INSTALLED_APPS = ['otree']
