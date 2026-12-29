"""Configs of 29/12/2026 (Videaste, Tuesday run).
Investors of Wed 30/12/2026 (EUROPE: France, Netherlands, Italy), Strategist scripts of 29/12:
  A23 "Oil work in Congo-Brazzaville: we read the contract before the law" (scene_open, opening (d) concrete scene)
  no. 59 "Crypto and digital assets in Central Africa: the draft licence, and its entry ticket" (big_open, opening (b) giant figure).
Actu of 29/12: COSUMAF draft licence for digital-asset service providers, the DRC is not CEMAC (ALERTE_RIVER, opening (h)), keyword FINTECH.
Promo of 29/12: ARSP, staying registered in 2027 (SOLUTION_CERT, opening (a) question), keyword ARSP.
python3 day_29-12-2026.py OUTDIR, then python3 make_day29.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
WOUT = os.path.join(OUT, 'wechat')
NB = '\xa0'
def nb(s, fr):
    s = re.sub(r'(\d) (days|jours|min|M\$|Md|M|bn|FCFA|%|years|ans|milliard|billion|millions)', lambda m: m.group(1) + NB + m.group(2), s)
    if fr: s = re.sub(r' ([?:!;%»])', NB + r'\1', s).replace('« ', '«' + NB)
    return s
def fix(o, fr):
    if isinstance(o, str): return nb(o, fr)
    if isinstance(o, list): return [fix(x, fr) for x in o]
    if isinstance(o, dict): return {k: (v if k in ('out', 'music', 'model', 'bg') else fix(v, fr)) for k, v in o.items()}
    return o

TEAM_EN = [['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'On the ground', 'fbg_logo.png']]
TEAM_FR = [['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Sur le terrain', 'fbg_logo.png']]
TEAM_ZH = [['Smart Lawyer', '法律服务', 'sl_logo.png'], ['First Business Group', '实地执行', 'fbg_logo.png']]
IC = {
 'EN': dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice',
            core='We know the roadblocks before you hit them, and we clear them.', core_gold=['roadblocks', 'clear'],
            cta_pre='Talk to us before you commit:', cta_main='Book a free 15 min call', cta_alt='or DM us',
            gain_title='WHAT YOU GAIN', of=' of ', team=TEAM_EN, myth_chip='MYTH', real_chip='REALITY'),
 'FR': dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique',
            core='Nous connaissons les blocages avant que vous les rencontriez, et nous les neutralisons.', core_gold=['blocages', 'neutralisons'],
            cta_pre='Parlez-nous avant de vous engager :', cta_main='Réservez un appel gratuit de 15 min', cta_alt='ou écrivez-nous',
            gain_title='CE QUE VOUS GAGNEZ', of=' sur ', team=TEAM_FR, myth_chip='IDÉE REÇUE', real_chip='RÉALITÉ'),
 'ZH': dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见',
            core='我们在您遇到障碍之前就了解它们，并为您扫清障碍。', core_gold=[],
            cta_pre='在您做出承诺之前，先与我们沟通：', cta_main='预约15分钟免费通话', cta_alt='或私信我们',
            gain_title='您的收获', of='/', team=TEAM_ZH, myth_chip='误区', real_chip='事实'),
}
INV, INV_ZH, PRV = [], [], []
def V(subj, date, kind, bg, scenes, en, fr, zh=None, hold=1.12, dest=None):
    dest = INV if dest is None else dest
    for lang, d, sj in (('EN', en, subj[0]), ('FR', fr, subj[1])):
        c = dict(IC[lang]); c.update(d); c.update(bg=bg, scenes=scenes, hold=hold, slow=1.08)
        c['out'] = os.path.join(OUT, f'SmartLawyer_{kind}_{sj}_{lang}_{date}_hugo.mp4')
        dest.append(fix(c, lang == 'FR'))
    if zh:
        c = dict(IC['ZH']); c.update(zh); c.update(bg=bg, scenes=scenes, hold=0.92, slow=1.0)
        c['out'] = os.path.join(WOUT, f'SmartLawyer_{kind}_{subj[0]}_ZH_{date}_hugo.mp4')
        INV_ZH.append(c)



G = [201, 162, 39]; I = [247, 244, 236]

# ============================== INVESTORS · 30/12/2026 · EUROPE (France, Netherlands, Italy) ==============================
DI = '30-12-2026'
SRC_JO = 'Official Journal of Congo No. 51, 17/12/2026 · Ecomatin, 18/12/2026'
SRC_JO_FR = 'JO du Congo n° 51, 17/12/2026 · Ecomatin, 18/12/2026'
# Investors 1 · A23 · read the contract before the law · opening (d) concrete scene
V(('Oil-Contract-Before-Law', 'Contrat-Petrolier-Avant-La-Loi'), DI, 'INVEST', 'tri',
  [['scene_open', 5.0], ['ctx_list', 4.6], ['steps_outline', 8.6], ['gain_center', 3.8], ['core_zoom', 3.6], ['cta', 4.6]],
  dict(tag='CONGO · OIL · LOCAL CONTENT',
       scene=[['Tuesday, 9:00, Paris.', G, 'Bold', 50], ['Your team is pricing an oil services bid for Congo.', I, 'Black', 78],
              ['The local-content law has been read.', I, 'ExtraBold', 58], ['Has anyone read the contract?', G, 'Black', 72]],
       scene_first=2, scene_icon='strike', strike_text='Reading the law only', scene_src='Sources: ' + SRC_JO,
       cost_title='17/12/2026',
       costs=['Official Journal: a production-sharing contract, approved by a law of 29/09/2026', 'Article 17: training and employment of Congolese staff',
              'The local duties sit in the contract itself'],
       cost_src='Sources: ' + SRC_JO,
       steps_title='How we work',
       steps=[['The permit’s contract', 'Read as published, for the permit you will work on'],
              ['Then the law, then your subcontract', 'The regulations next, then your subcontract, clause by clause'],
              ['One duty, one proof', 'Hiring, training, tenders: who carries it, what the operator will ask for']],
       gain_line='Your bid prices what is really required.',
       gain=['No surprise after award', 'Each duty, its proof', 'One contract at a time']),
  dict(tag='CONGO · PÉTROLE · CONTENU LOCAL',
       scene=[['Mardi, 9 h, Paris.', G, 'Bold', 50], ['Votre équipe chiffre une offre de services pétroliers au Congo.', I, 'Black', 74],
              ['La loi sur le contenu local a été lue.', I, 'ExtraBold', 58], ['Et le contrat, quelqu’un l’a lu ?', G, 'Black', 72]],
       scene_first=2, scene_icon='strike', strike_text='Lire seulement la loi', scene_src='Sources : ' + SRC_JO_FR,
       cost_title='17/12/2026',
       costs=['Journal officiel : un contrat de partage de production approuvé par une loi du 29/09/2026', 'Article 17 : formation et emploi du personnel congolais',
              'Les obligations locales sont dans le contrat lui-même'],
       cost_src='Sources : ' + SRC_JO_FR,
       steps_title='Notre méthode',
       steps=[['Le contrat du permis', 'Lu tel que publié, pour le permis où vous travaillerez'],
              ['Puis la loi, puis votre sous-contrat', 'Les textes d’application, puis votre sous-contrat, clause par clause'],
              ['Une obligation, une preuve', 'Recrutement, formation, appels d’offres : qui la porte, ce que l’opérateur demandera']],
       gain_line='Votre offre chiffre ce qui est vraiment exigé.',
       gain=['Pas de surprise', 'Une preuve par obligation', 'Un contrat à la fois']),
  dict(tag='刚果（布） · 石油 · 本地成分',
       scene=[['周二上午9点，巴黎。', G, 'Bold', 50], ['您的团队正在为刚果（布）的石油服务投标报价。', I, 'Black', 74],
              ['本地成分法律已经读过了。', I, 'ExtraBold', 58], ['那么合同，有人读过吗？', G, 'Black', 72]],
       scene_first=2, scene_icon='strike', strike_text='只读法律', scene_src='来源：刚果（布）《政府公报》第51期，2026年12月17日 · Ecomatin，2026年12月18日',
       cost_title='17/12/2026',
       costs=['《政府公报》：一份产品分成合同，经2026年9月29日的法律批准', '第17条：刚果籍员工的培训与雇用', '本地义务就写在合同本身之中'],
       cost_src='来源：刚果（布）《政府公报》第51期 · Ecomatin',
       steps_title='我们的工作方法',
       steps=[['许可区块的合同', '按公布文本阅读您作业区块的合同'],
              ['然后是法律和分包合同', '先读实施条例，再逐条审阅您的分包合同'],
              ['一项义务，一份证明', '招聘、培训、招标：由谁承担，作业者将要求什么证明']],
       gain_line='报价只计入真正的要求。',
       gain=['中标后没有意外', '每项义务都有证明', '每份合同单独审阅'], core='障碍未到，我们先知；\n障碍出现，我们清除。'), hold=1.12)

# Investors 2 · no. 59 · COSUMAF draft licence for digital-asset service providers · opening (b) giant figure
SRC_C = 'Agence Ecofin, 28/12/2026 · Droit Médias Finance, 23/12/2026'
V(('Digital-Asset-Draft-Licence', 'Agrement-Actifs-Numeriques'), DI, 'INVEST', 'grad',
  [['big_open', 4.6], ['ctx_card', 5.2], ['step1', 2.8], ['step2', 2.8], ['step3', 2.8], ['gain_pills', 3.8], ['core_fade', 3.4], ['cta', 4.6]],
  dict(tag='CEMAC · CONGO · DIGITAL ASSETS', big_txt='6', big_label='CEMAC countries',
       q='Planning a digital-asset service in Central Africa? Here is the draft ticket.',
       date='23/01/2027', date_what='COSUMAF draft rules for digital-asset service providers: open for comments since 23/12/2026.',
       ctx1='Draft minimum capital: 50 M, 300 M or 1 bn FCFA, by category.', ctx2='A draft, not law. Nothing is in force yet.',
       ctx_src='Sources: ' + SRC_C,
       steps_title='How we work',
       steps=[['Your service, its category', 'Draft minimum capital: 50 M, 300 M or 1 bn FCFA'],
              ['Form and local presence', 'What the draft asks for, before you choose a structure'],
              ['Comments before 23/01', 'Then the final text, read again before you file']],
       gain_line='Capital and structure set on the text, not on a headline.',
       gain=['Category known', 'Structure chosen early', 'Open points listed']),
  dict(tag='CEMAC · CONGO · ACTIFS NUMÉRIQUES', big_txt='6', big_label='pays de la CEMAC',
       q='Un service d’actifs numériques en Afrique centrale ? Voici le ticket du projet.',
       date='23/01/2027', date_what='Projets de la COSUMAF sur les prestataires de services sur actifs numériques : en consultation depuis le 23/12/2026.',
       ctx1='Capital minimum du projet : 50 M, 300 M ou 1 Md FCFA, selon la catégorie.', ctx2='Un projet, pas une loi. Rien n’est encore en vigueur.',
       ctx_src='Sources : ' + SRC_C,
       steps_title='Notre méthode',
       steps=[['Votre service, sa catégorie', 'Capital minimum du projet : 50 M, 300 M ou 1 Md FCFA'],
              ['Forme et présence locale', 'Ce que le projet demande, avant de choisir une structure'],
              ['Observations avant le 23/01', 'Puis le texte définitif, relu avant le dépôt']],
       gain_line='Capital et structure fixés sur le texte, pas sur un titre de presse.',
       gain=['Catégorie connue', 'Structure choisie tôt', 'Points ouverts listés']), hold=1.12)

# ============================== ACTU · 29/12/2026 · COSUMAF draft licence, the DRC is not CEMAC ==============================
D = '29-12-2026'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
actu_en = dict(EN, model='ALERTE_RIVER', hold=1.12, slow=1.0, kicker='CEMAC · DRC · FINTECH',
  hook='Your Kinshasa fintech wants Brazzaville? Different regulator.', north='BRAZZAVILLE · CEMAC', south='KINSHASA · DRC',
  barrier='OTHER REGULATOR', map_note='The DRC is not in CEMAC.',
  date_big='23/01/2027', date_text='COSUMAF draft crypto rules: comments until this date',
  date_note='Consultation opened on 23/12/2026 · draft rules for digital-asset service providers',
  rows_kicker='DRAFT · NOT YET IN FORCE', rows_title='Three points',
  rows=[['One licence, 6 countries', 'In the draft, one licence would cover all six'],
        ['Minimum capital: 50 M · 300 M · 1 bn FCFA', 'Draft thresholds, by category'],
        ['The DRC is not CEMAC', 'Your Central Bank of Congo licence does not cover Brazzaville']],
  rows_src='Sources: ' + SRC_C,
  cta_pre='Fintech on both banks? Comment', cta_kw='FINTECH', cta_line='for a free 15-min call',
  subs={'open': 'Votre fintech de Kinshasa vise Brazzaville ? Autre régulateur : la RDC n’est pas dans la CEMAC.',
        'date': 'Projets de la COSUMAF sur la crypto : observations jusqu’au 23/01/2027.',
        'rows': 'Projet : un agrément pour 6 pays, 50 M à 1 Md FCFA de capital ; l’agrément BCC ne couvre pas Brazzaville.',
        'cta': 'Commentez FINTECH pour un appel gratuit de 15 minutes.'},
  out=os.path.join(OUT, f'SmartLawyer_COSUMAF-Crypto-Licence_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_RIVER', hold=1.12, slow=1.0, kicker='CEMAC · RDC · FINTECH',
  hook='Votre fintech de Kinshasa vise Brazzaville ? Autre régulateur.', north='BRAZZAVILLE · CEMAC', south='KINSHASA · RDC',
  barrier='AUTRE RÉGULATEUR', map_note='La RDC n’est pas dans la CEMAC.',
  date_big='23/01/2027', date_text='Projets crypto de la COSUMAF : observations jusqu’à cette date',
  date_note='Consultation ouverte le 23/12/2026 · projets pour les prestataires de services sur actifs numériques',
  rows_kicker='PROJET · PAS ENCORE EN VIGUEUR', rows_title='Trois points',
  rows=[['Un agrément, 6 pays', 'Dans le projet, un seul agrément couvrirait les six'],
        ['Capital minimum : 50 M · 300 M · 1 Md FCFA', 'Seuils du projet, selon la catégorie'],
        ['La RDC, hors CEMAC', 'Votre agrément BCC ne couvre pas Brazzaville']],
  rows_src='Sources : ' + SRC_C,
  cta_pre='Une fintech sur les deux rives ? Commentez', cta_kw='FINTECH', cta_line='pour 15 minutes offertes',
  out=os.path.join(OUT, f'SmartLawyer_COSUMAF-Agrement-Crypto_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_RIVER', hold=1.08, slow=1.0, kicker='CEMAC · 刚果（金） · 金融科技',
  hook='金沙萨的金融科技公司想进入布拉柴维尔？监管机构不同。', north='布拉柴维尔 · CEMAC', south='金沙萨 · 刚果（金）',
  barrier='另一监管机构', map_note='刚果（金）不是CEMAC成员国。',
  date_big='23/01/2027', date_text='中部非洲金融市场监管机构COSUMAF：加密资产规则草案征询意见截至此日',
  date_note='征询于2026年12月23日启动 · 数字资产服务提供商规则草案',
  rows_kicker='草案 · 尚未生效', rows_title='三个要点',
  rows=[['一张牌照 = CEMAC六国', '根据草案，一张牌照可覆盖全部六国'],
        ['最低资本：5000万／3亿／10亿', '中非法郎，草案门槛，按类别划分'],
        ['刚果（金）不属于CEMAC', '刚果中央银行的牌照不覆盖布拉柴维尔']],
  rows_src='来源：Agence Ecofin，2026年12月28日 · Droit Médias Finance，2026年12月23日',
  cta_pre='两岸都有业务？请评论', cta_kw='FINTECH', cta_line='预约15分钟免费通话',
  out=os.path.join(WOUT, f'SmartLawyer_COSUMAF-Crypto-Licence_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 29/12/2026 · ARSP: stay registered in 2027 ==============================
SRC_A = 'Sources: Radio Okapi, 14/11/2026 · Mediacongo · Law\xa0No.\xa017/001'
promo_en = dict(EN, model='SOLUTION_CERT', hold=1.06, slow=1.0,
  hook='Your ARSP certificate: still good in January?', cert_head='ARSP CERTIFICATE', cert_sub='Subcontracting · DRC',
  open_note='Registered in 2026 does not mean compliant in 2027.',
  rule_kicker='SINCE 01/12/2026', rule_big='Checks to stay registered',
  rule_text='Valid tax clearance, declared real owners, 51% Congolese capital.', src=SRC_A,
  steps_title='Before your next order:\n3 checks',
  steps=[['Tax clearance, up to date', 'Valid, to stay in the system'],
         ['51% Congolese, still', 'Even after a share sale during the year'],
         ['Real owners, as of today', 'Your declaration matches who owns the company']],
  team_title='Smart Lawyer (legal)\n+ First Business Group\n(on the ground)', team=IC['EN']['team'],
  cta_pre='Comment', cta_kw='ARSP', cta_line='Free 15-min consultation', cta_price='Price on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_ARSP-Stay-Registered_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_CERT', hold=1.06, slow=1.0,
  hook='Votre attestation ARSP vaut-elle encore en janvier ?', cert_head='ATTESTATION ARSP', cert_sub='Sous-traitance · RDC',
  open_note='Inscrit en 2026 ne veut pas dire en règle en 2027.',
  rule_kicker='DEPUIS LE 01/12/2026', rule_big='Contrôles pour rester inscrit',
  rule_text='Quitus valide, vrais propriétaires, 51 % congolais.',
  src='Sources : Radio Okapi, 14/11/2026 · Mediacongo · loi\xa0n°\xa017/001',
  steps_title='Avant la prochaine commande :\n3 vérifications',
  steps=[['Quitus fiscal à jour', 'Valide, pour rester dans le système'],
         ['51 % congolais, toujours', 'Même après une cession de parts dans l’année'],
         ['Vrais propriétaires, à jour', 'Votre déclaration correspond aux détenteurs d’aujourd’hui']],
  team_title='Smart Lawyer (juridique)\n+ First Business Group\n(sur le terrain)', team=IC['FR']['team'],
  cta_pre='Commentez', cta_kw='ARSP', cta_line='Consultation gratuite de 15 min', cta_price='Prix sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_ARSP-Rester-Inscrit_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
