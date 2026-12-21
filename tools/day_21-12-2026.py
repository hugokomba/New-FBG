"""Configs of 21/12/2026 (Videaste, Monday run).
Investors of Tue 22/12/2026 (UAE + Qatar), Strategist's scripts of 21/12: A15 'Speed you can check' (big_open, opening (b))
and no. 31 'Concentrate export ban' (scene_open, opening (d)). Actu of 21/12: 60 days for DRC power incentives (ALERTE_Q,
opening (a)). Promo of 21/12: company set-up, branch limited to 2 years under OHADA art. 120 (SOLUTION_MYTH, opening (g)).
python3 day_21-12-2026.py OUTDIR -> example_invest_22-12-2026.json, example_invest_22-12-2026_ZH.json,
example_daily_ACTU_21-12-2026.json, example_daily_ACTU_21-12-2026_ZH.json, example_daily_PROMO_21-12-2026.json
then python3 make_day21.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
WOUT = os.path.join(OUT, 'wechat')
NB = '\xa0'
def nb(s, fr):
    s = re.sub(r'(\d) (days|jours|min|M\$|%|years|ans)', lambda m: m.group(1) + NB + m.group(2), s)
    if fr: s = re.sub(r' ([?:!;%»])', NB + r'\1', s).replace('« ', '«' + NB)
    return s
def fix(o, fr):
    if isinstance(o, str): return nb(o, fr)
    if isinstance(o, list): return [fix(x, fr) for x in o]
    if isinstance(o, dict): return {k: (v if k in ('out', 'music', 'model', 'bg') else fix(v, fr)) for k, v in o.items()}
    return o
IVO = [247, 244, 236]; SOFT = [178, 186, 200]; GOLDL = [201, 162, 39]

# ============================== INVESTORS · 22/12/2026 · UAE + Qatar ==============================
DI = '22-12-2026'
TEAM_EN = [['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'On the ground', 'fbg_logo.png']]
TEAM_FR = [['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Sur le terrain', 'fbg_logo.png']]
TEAM_ZH = [['Smart Lawyer', '法律服务', 'sl_logo.png'], ['First Business Group', '实地执行', 'fbg_logo.png']]
IC = {
 'EN': dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice',
            core='We know the roadblocks before you hit them, and we clear them.', core_gold=['roadblocks', 'clear'],
            cta_pre='Talk to us before you commit:', cta_main='Book a free 15 min call', cta_alt='or DM us',
            gain_title='WHAT YOU GAIN', of=' of ', team=TEAM_EN),
 'FR': dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique',
            core='Nous connaissons les blocages avant que vous les rencontriez, et nous les neutralisons.', core_gold=['blocages', 'neutralisons'],
            cta_pre='Parlez-nous avant de vous engager :', cta_main='Réservez un appel gratuit de 15 min', cta_alt='ou écrivez-nous',
            gain_title='CE QUE VOUS GAGNEZ', of=' sur ', team=TEAM_FR),
 'ZH': dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见',
            core='我们在您遇到障碍之前就了解它们，并为您扫清障碍。', core_gold=[],
            cta_pre='在您做出承诺之前，先与我们沟通：', cta_main='预约15分钟免费通话', cta_alt='或私信我们',
            gain_title='您的收获', of='/', team=TEAM_ZH),
}
INV, INV_ZH = [], []
def V(subj, bg, scenes, en, fr, zh=None):
    for lang, d, sj in (('EN', en, subj[0]), ('FR', fr, subj[1])):
        c = dict(IC[lang]); c.update(d); c.update(bg=bg, scenes=scenes, hold=1.15, slow=1.08)
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{sj}_{lang}_{DI}_hugo.mp4')
        INV.append(fix(c, lang == 'FR'))
    if zh:
        c = dict(IC['ZH']); c.update(zh); c.update(bg=bg, scenes=scenes, hold=0.97, slow=1.0)
        c['out'] = os.path.join(WOUT, f'SmartLawyer_INVEST_{subj[0]}_ZH_{DI}_hugo.mp4')
        INV_ZH.append(c)

SRC_C = 'Khaleej Times · Gulf Today, 30/10/2026'
# Investors 1 · A15 · Speed you can check · opening (b) giant date
V(('Speed-You-Can-Check', 'Rapidite-Verifiable'), 'dots',
  [['big_open', 4.4], ['ctx_card', 5.0], ['steps_outline', 8.8], ['gain_icons', 3.8], ['core_fade', 3.6], ['cta', 4.6]],
  dict(tag='DRC · MARKET ENTRY · OUR APPROACH', big_txt='30/10', arc_deg=360, big_size=270,
       big_label='2026 · UAE–DRC CEPA in force', q='Fast decisions in the DRC start before your flight.',
       date='30/10/2026', date_what='UAE–DRC trade agreement (CEPA): in force',
       ctx1='It lowers tariffs.', ctx2='It does not create your local entity or your licences.', ctx_src='Sources: ' + SRC_C,
       steps_title='How we work',
       steps=[['Who decides, in which order', 'Each authority, each step, and what must be in hand before the next one'],
              ['File complete before day one', 'Documents certified and translated, signatories identified, before you land'],
              ['One status note a week', 'Smart Lawyer holds the legal file, First Business Group follows each counter: done, pending, uncertain']],
       gain_line='We track timing. We never promise it.', gain=['A known sequence', 'Informed decisions', 'No surprise mid-way']),
  dict(tag='RDC · ENTRÉE SUR LE MARCHÉ · NOTRE APPROCHE', big_txt='30/10', arc_deg=360, big_size=270,
       big_label='2026 · CEPA Émirats–RDC en vigueur', q='En RDC, une décision rapide commence avant votre vol.',
       date='30/10/2026', date_what='Accord commercial Émirats–RDC (CEPA) : en vigueur',
       ctx1='Il baisse les droits de douane.', ctx2='Il ne crée ni votre entité locale ni vos autorisations.', ctx_src='Sources : ' + SRC_C,
       steps_title='Notre méthode',
       steps=[['Qui décide, dans quel ordre', 'Chaque autorité, chaque étape, et ce qu’il faut avoir en main avant la suivante'],
              ['Dossier complet avant l’arrivée', 'Pièces certifiées et traduites, signataires identifiés, avant votre vol'],
              ['Un point par semaine', 'Smart Lawyer tient le dossier juridique, First Business Group suit chaque guichet : fait, en cours, incertain']],
       gain_line='Nous suivons les délais. Nous ne les promettons jamais.', gain=['Une séquence claire', 'Des choix éclairés', 'Aucune surprise']),
  dict(tag='刚果（金） · 市场准入 · 我们的方法', big_txt='30/10', arc_deg=360, big_size=270,
       big_label='2026 · 阿联酋–刚果（金）CEPA生效', q='在刚果（金）快速决策，从您登机之前就开始。',
       date='30/10/2026', date_what='阿联酋–刚果（金）贸易协定（CEPA）：已生效',
       ctx1='它降低关税。', ctx2='它不会替您设立当地实体，也不会替您取得许可。', ctx_src='来源：Khaleej Times · Gulf Today，2026年10月30日',
       steps_title='我们的方法',
       steps=[['谁来决定，按什么顺序', '每个主管部门、每个步骤，以及进入下一步之前必须备齐的材料'],
              ['抵达之前备齐文件', '文件已认证并翻译，签字人已确定，在您抵达之前完成'],
              ['每周一份进度说明', 'Smart Lawyer负责法律文件，First Business Group实地跟进每个窗口：已完成、进行中、不确定']],
       gain_line='我们跟踪时间，但从不承诺时间。', gain=['已知的流程', '明智的决策', '中途没有意外']))

SRC_K = 'TimesLive, 06/08/2026 · Ecomatin, 07/08/2026 · AllAfrica, 30/11/2026 · S&P Global, 23/11/2026'
# Investors 2 · no. 31 · concentrate export ban · opening (d) concrete scene
V(('Concentrate-Export-Ban', 'Interdiction-Concentres'), 'grad',
  [['scene_open', 4.8], ['ctx_cards', 5.2], ['steps_list', 8.6], ['gain_pills', 3.8], ['core_lines', 3.6], ['cta', 4.6]],
  dict(tag='DRC · MINING · COPPER & COBALT',
       scene=[['Kolwezi, loading day.', IVO, 'Black', 86], ['Your copper and cobalt cargo is ready to leave.', SOFT, 'SemiBold', 54],
              ['First question: is it a concentrate?', GOLDL, 'ExtraBold', 74]],
       scene_first=1, scene_icon='barrier', scene_label='Export?', scene_src='Illustrative scene, not a client case',
       cost_title='WHAT THE ORDER SAYS',
       costs=['29/06/2026: export of copper and cobalt concentrates banned', 'One-year waivers can be granted', 'Cobalt: exports suspended since 30/11/2026'],
       cost_src='Sources: ' + SRC_K,
       steps_title='What we check',
       steps=[['What exactly is the product?', 'Classified under the order’s list: concentrate, or a more processed product'],
              ['Who may ask for a waiver', 'Your supplier, title holder or approved entity, on technical or economic grounds'],
              ['Contracts tied to the permission', 'Offtake and financing linked to the export permission and its one-year term; cobalt tracked separately']],
       gain_line='No surprise at loading.', gain=['What can leave the country', 'Under which permission', 'For how long']),
  dict(tag='RDC · MINES · CUIVRE ET COBALT',
       scene=[['Kolwezi, jour de chargement.', IVO, 'Black', 86], ['Votre cargaison de cuivre et de cobalt est prête à partir.', SOFT, 'SemiBold', 54],
              ['Première question : est-ce un concentré ?', GOLDL, 'ExtraBold', 74]],
       scene_first=1, scene_icon='barrier', scene_label='Export ?', scene_src='Scène d’illustration, pas un dossier client',
       cost_title='CE QUE DIT L’ARRÊTÉ',
       costs=['29/06/2026 : export des concentrés de cuivre et de cobalt interdit', 'Des dérogations d’un an peuvent être accordées', 'Cobalt : exportations suspendues depuis le 30/11/2026'],
       cost_src='Sources : ' + SRC_K,
       steps_title='Ce que nous vérifions',
       steps=[['Quel est exactement le produit ?', 'Classé selon la nomenclature de l’arrêté : concentré, ou produit plus élaboré'],
              ['Qui peut demander la dérogation', 'Votre fournisseur, titulaire minier ou entité agréée, pour motifs techniques ou économiques'],
              ['Des contrats liés à l’autorisation', 'Achat et financement liés à l’autorisation d’exporter et à sa durée d’un an ; cobalt suivi à part']],
       gain_line='Aucune surprise au chargement.', gain=['Ce qui peut sortir du pays', 'Avec quelle autorisation', 'Pour combien de temps']))

# ============================== ACTU · 21/12/2026 · 60 days for DRC power ==============================
D = '21-12-2026'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
SRC_E = 'actualite.cd · Bénin Web TV, 20/12/2026'
SRC_L = 'IFRI, 04/2025 · actualite.cd, 20/12/2026'
actu_en = dict(EN, model='ALERTE_Q', hold=1.15, slow=1.0, kicker='DRC · ENERGY · 105TH COUNCIL OF MINISTERS',
  q='60 days to make DRC power attractive. What do you do meanwhile?',
  eq=[['18/12/2026', 'w'], ['↓', 'o'], ['60 DAYS', 'r'], ['↓', 'o'], ['AN INCENTIVE PACKAGE', 'g']], date='NOT ADOPTED YET',
  council_kicker='On 18 December, the President gave the government', council_date='60 DAYS',
  council_line='to propose incentives for power investors', src='Sources: ' + SRC_E,
  check_chip='WHAT WE DO',
  decisions=[['Build on the law in force', 'Since Law 14/011 of 17/06/2014, SNEL no longer holds a monopoly: private producers can invest.',
              'Smart Lawyer checks which title your project needs, and from whom.'],
             ['Document your project now', 'The Chamber of Mines, the FEC energy commission, SNEL and the regulator are to be consulted.',
              'First Business Group follows the consultation on the ground.'],
             ['Run two models, not one', 'On the list: tax and customs incentives, contract security, predictable tariffs, power–mining partnerships.',
              'Model with and without incentives. Never bank on an unpublished text.']],
  still_kicker='STILL OPEN', still=['Which incentives will be adopted', 'When the text will be published', 'How they will apply'],
  cta_pre='A power or mining project? Comment', cta_kw='ENERGY', cta_line='for a free 15 min call',
  subs=dict(open='60 jours pour rendre l’électricité attractive en RDC. Que faire d’ici là ? Rien n’est encore adopté.',
            council='Le 18 décembre, le président a donné 60 jours au gouvernement pour proposer des incitations aux investisseurs de l’électricité.',
            dec1='Partir de la loi en vigueur : depuis la loi 14/011 de 2014, la SNEL n’a plus le monopole.',
            dec2='Documenter votre projet maintenant : Chambre des mines, FEC, SNEL et régulateur seront consultés.',
            dec3='Deux modèles : avec et sans incitations. Jamais sur un texte non publié.',
            still='Encore ouvert : quelles incitations, quand, comment elles s’appliqueront.',
            cta='Un projet électrique ou minier ? Commentez ÉNERGIE pour 15 minutes offertes.'),
  out=os.path.join(OUT, f'SmartLawyer_Power-60-Days_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_Q', hold=1.15, slow=1.0, kicker='RDC · ÉNERGIE · 105e CONSEIL DES MINISTRES',
  q='60 jours pour rendre l’électricité attractive. Que faire d’ici là ?',
  eq=[['18/12/2026', 'w'], ['↓', 'o'], ['60 JOURS', 'r'], ['↓', 'o'], ['UN PAQUET D’INCITATIONS', 'g']], date='PAS ENCORE ADOPTÉ',
  council_kicker='Le 18 décembre, le président a donné au gouvernement', council_date='60 JOURS',
  council_line='pour proposer des incitations aux investisseurs de l’électricité', src='Sources : ' + SRC_E,
  check_chip='CE QUE NOUS FAISONS',
  decisions=[['Partir de la loi en vigueur', 'Depuis la loi n° 14/011 du 17/06/2014, la SNEL n’a plus le monopole : le privé peut investir.',
              'Smart Lawyer vérifie quel titre exige votre projet, et auprès de qui.'],
             ['Documenter votre projet maintenant', 'Chambre des mines, commission énergie de la FEC, SNEL et régulateur seront consultés.',
              'First Business Group suit la concertation sur le terrain.'],
             ['Deux modèles, pas un', 'Au programme : fiscalité, douane, sécurité des contrats, tarifs prévisibles, partenariats électricité–mines.',
              'Calculer avec et sans incitations. Jamais sur un texte non publié.']],
  still_kicker='ENCORE OUVERT', still=['Quelles incitations seront adoptées', 'Quand le texte sera publié', 'Comment chaque mesure s’appliquera'],
  cta_pre='Un projet électrique ou minier ? Commentez', cta_kw='ÉNERGIE', cta_line='pour 15 minutes offertes',
  out=os.path.join(OUT, f'SmartLawyer_Electricite-60-Jours_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_Q', hold=1.1, slow=1.0, kicker='刚果（金） · 能源 · 第105次部长会议',
  q='60天让刚果（金）电力更具吸引力。在此期间您该做什么？',
  eq=[['18/12/2026', 'w'], ['↓', 'o'], ['60天', 'r'], ['↓', 'o'], ['一揽子激励措施', 'g']], date='尚未通过',
  council_kicker='2026年12月18日，总统要求政府在', council_date='60天内',
  council_line='提出面向电力投资者的激励措施', src='来源：actualite.cd · Bénin Web TV，2026年12月20日',
  check_chip='我们的做法',
  decisions=[['以现行法律为基础', '自2014年6月17日第14/011号法律起，刚果国家电力公司（SNEL）不再垄断：私营企业可投资电力。',
              'Smart Lawyer核查您的项目需要哪种许可，以及向哪个部门申请。'],
             ['现在就整理项目文件', '矿业商会、FEC能源委员会、SNEL和监管机构将参与磋商。',
              'First Business Group实地跟进磋商。'],
             ['两套模型，而非一套', '清单包括：税收和关税激励、合同保障、可预期的电价、电力与矿业合作。',
              '分别按有激励和无激励测算。绝不依赖尚未公布的文本。']],
  still_kicker='尚未明确', still=['将通过哪些激励措施', '文本何时公布', '每项措施如何适用'],
  cta_pre='电力或矿业项目？请评论', cta_kw='ENERGY', cta_line='预约15分钟免费通话',
  out=os.path.join(WOUT, f'SmartLawyer_Power-60-Days_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 21/12/2026 · company set-up, branch = 2 years ==============================
SRC_P = 'Deloitte Société d’Avocats, 05/02/2025 · Legavox, 10/12/2013'
promo_en = dict(EN, model='SOLUTION_MYTH', hold=1.08, slow=1.0,
  myth_lbl='MYTH', real_lbl='REALITY', myth='A branch is a permanent way into Kinshasa.',
  reality='Under OHADA law, a foreign company’s branch must be transferred into a local company within 2 years.',
  real_src='OHADA Uniform Act on commercial companies, art. 120',
  clock_kicker='DRC · CONGO-BRAZZAVILLE · OHADA', clock_title='The clock of a branch',
  clk=[['0', 'Branch created'], ['2 years', 'Transfer into a local company'], ['4 years', 'Maximum, with the waiver']],
  clock_line='A waiver from the Minister of Commerce adds 2 years, once.', clock_src='Sources: ' + SRC_P,
  steps_title='Before the deadline: 3 steps',
  steps=[['Note the date', 'Registration: the 2 years run from the branch’s creation'], ['Subsidiary or waiver', 'Choose before the deadline, not after'],
         ['Prepare the transfer', 'Assets, contracts and staff, with the tax cost assessed first']],
  team_title='Smart Lawyer (legal)\n+ First Business Group\n(on the ground)', team=TEAM_EN,
  cta_pre='Comment', cta_kw='CREATE', cta_line='Free 15 min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Branch-Two-Years_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_MYTH', hold=1.08, slow=1.0,
  myth_lbl='IDÉE REÇUE', real_lbl='RÉALITÉ', myth='Une succursale, c’est une entrée permanente à Kinshasa.',
  reality='En droit OHADA, la succursale d’une société étrangère doit être apportée à une société locale dans les 2 ans.',
  real_src='Acte uniforme OHADA sur les sociétés commerciales, art. 120',
  clock_kicker='RDC · CONGO-BRAZZAVILLE · OHADA', clock_title='L’horloge d’une succursale',
  clk=[['0', 'Création de la succursale'], ['2 ans', 'Apport à une société locale'], ['4 ans', 'Maximum, avec la dispense']],
  clock_line='Une dispense du ministre du Commerce ajoute 2 ans, une seule fois.', clock_src='Sources : ' + SRC_P,
  steps_title='Avant l’échéance : 3 étapes',
  steps=[['Notez la date', 'Immatriculation : les 2 ans courent dès la création'], ['Filiale ou dispense', 'Choisissez avant l’échéance, pas après'],
         ['Préparez l’apport', 'Actifs, contrats et salariés, en chiffrant d’abord le coût fiscal']],
  team_title='Smart Lawyer (juridique)\n+ First Business Group (terrain)', team=TEAM_FR,
  cta_pre='Commentez', cta_kw='CRÉER', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Succursale-Deux-Ans_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
