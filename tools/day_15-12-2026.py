"""Configs of 15/12/2026: actu 'Two Congos, two mining codes' (ALERTE_NEQ, EN/FR/ZH) and promo ARSP subcontractor
eligibility (SOLUTION_DOC, EN/FR). python3 day_15-12-2026.py OUTDIR -> example_daily_ACTU_15-12-2026.json,
example_daily_ACTU_15-12-2026_ZH.json, example_daily_PROMO_15-12-2026.json; then python3 make_day15.py <json>."""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
NB = '\xa0'
def nb(s, fr):
    s = re.sub(r'(\d) (days|jours|km²|min|M\$|%)', lambda m: m.group(1) + NB + m.group(2), s)
    if fr: s = re.sub(r' ([?:!;%»])', NB + r'\1', s).replace('« ', '«' + NB)
    return s
def fix(o, fr):
    if isinstance(o, str): return nb(o, fr)
    if isinstance(o, list): return [fix(x, fr) for x in o]
    if isinstance(o, dict): return {k: (v if k in ('out', 'music', 'model') else fix(v, fr)) for k, v in o.items()}
    return o
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
SRC_EN = 'Sources: Official Journal of Congo, 20/04/2026 · Fieldfisher, 11/08/2026 · Norton Rose Fulbright, 02/2018 · Herbert Smith Freehills, 04/2018 · S&P Global, 22/07/2026'
SRC_FR = 'Sources : JO du Congo, 20/04/2026 · Fieldfisher, 11/08/2026 · Norton Rose Fulbright, 02/2018 · Herbert Smith Freehills, 04/2018 · S&P Global, 22/07/2026'

actu_en = dict(EN, model='ALERTE_NEQ', hold=1.1, slow=1.0, kicker='CONGO-BRAZZAVILLE + DRC · MINING',
  myth_chip='MYTH', myth='“10% to the State” is the same rule in both Congos.', real_chip='REALITY',
  reality='Same figure. Two codes, two mechanisms.', neq=['10 %', '10 %'],
  cmp_title='Two Congos, two mining codes',
  left=dict(head='BRAZZAVILLE', ref='Law 1-2026 of 18/04/2026 · art. 9', rows=['10% free, from the grant of the title', 'The State may buy up to 25% more, paid']),
  right=dict(head='KINSHASA', ref='Mining Code revised in 2018', rows=['10% free and non-dilutable', '+5% at each renewal', '10% held by Congolese nationals']),
  cmp_src=SRC_EN,
  cq_title='One shareholders’ agreement per country', cq=['Who funds the State’s share', 'Who is diluted', 'How you exit'],
  checks_title='What we check first',
  checks=[['Which code governs each title', 'Brazzaville or Kinshasa, title by title'],
          ['The State’s stake', 'Today, and at the next renewal'],
          ['Your shareholders’ agreement', 'Does it price that stake?']],
  cta_pre='Which Congo is your next title in? Comment', cta_kw='CODE', cta_line='for a free 15-min call',
  subs=dict(open='Mythe : « 10 % pour l’État », même règle dans les deux Congo. Réalité : même chiffre, deux codes, deux mécaniques.',
            cmp='Brazzaville : 10 % gratuits dès l’octroi, jusqu’à 25 % de plus payants. Kinshasa : 10 % non diluables, +5 % par renouvellement, 10 % de Congolais.',
            cq='Un pacte d’actionnaires par pays : qui finance la part de l’État, qui est dilué, comment on sort.',
            checks='Nous vérifions : quel code régit chaque titre, la part de l’État, et si votre pacte la chiffre.',
            cta='Commentez CODE pour 15 minutes offertes.'),
  out=os.path.join(OUT, 'SmartLawyer_Two-Congos-Mining-Codes_EN_15-12-2026_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_NEQ', hold=1.1, slow=1.0, kicker='CONGO-BRAZZAVILLE + RDC · MINES',
  myth_chip='MYTHE', myth='« 10 % pour l’État », c’est la même règle dans les deux Congo.', real_chip='RÉALITÉ',
  reality='Même chiffre. Deux codes, deux mécaniques.', neq=['10 %', '10 %'],
  cmp_title='Deux Congo, deux codes miniers',
  left=dict(head='BRAZZAVILLE', ref='Loi 1-2026 du 18/04/2026 · art. 9', rows=['10 % gratuits dès l’octroi du titre', 'L’État peut acquérir jusqu’à 25 % de plus, payants']),
  right=dict(head='KINSHASA', ref='Code minier révisé en 2018', rows=['10 % gratuits et non diluables', '+5 % à chaque renouvellement', '10 % détenus par des Congolais']),
  cmp_src=SRC_FR,
  cq_title='Un pacte d’actionnaires par pays', cq=['Qui finance la part de l’État', 'Qui est dilué', 'Comment on sort'],
  checks_title='Ce que nous vérifions d’abord',
  checks=[['Quel code régit chaque titre', 'Brazzaville ou Kinshasa, titre par titre'],
          ['La part de l’État', 'Aujourd’hui, et au prochain renouvellement'],
          ['Votre pacte d’actionnaires', 'La chiffre-t-il ?']],
  cta_pre='Dans quel Congo est votre prochain titre ? Commentez', cta_kw='CODE', cta_line='pour 15 minutes offertes',
  out=os.path.join(OUT, 'SmartLawyer_Deux-Congo-Codes-Miniers_FR_15-12-2026_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_NEQ', hold=1.0, slow=1.0, kicker='刚果（布） + 刚果（金） · 矿业',
  myth_chip='误区', myth='“国家占10%”在两个刚果是同一条规则。', real_chip='事实',
  reality='数字相同，两部法典，两种机制。', neq=['10%', '10%'],
  cmp_title='两个刚果，两部矿业法',
  left=dict(head='布拉柴维尔', ref='2026年4月18日第1-2026号法律 · 第9条', rows=['授予矿权时即获10%免费股份', '国家可再有偿取得最多25%']),
  right=dict(head='金沙萨', ref='2018年修订的《矿业法》', rows=['10%免费且不可稀释', '每次续期增加5%', '10%由刚果国民持有']),
  cmp_src='来源：刚果（布）《官方公报》，2026年4月20日 · Fieldfisher，2026年8月11日 · Norton Rose Fulbright，2018年2月 · Herbert Smith Freehills，2018年4月 · S&P Global，2026年7月22日',
  cq_title='每个国家一份股东协议', cq=['谁为国家股份出资', '谁被稀释', '如何退出'],
  checks_title='我们首先核查什么',
  checks=[['每个矿权适用哪部法典', '布拉柴维尔还是金沙萨，逐一核查'],
          ['国家所占股份', '现在及下次续期时'],
          ['您的股东协议', '是否已对该股份作价？']],
  cta_pre='您的下一个矿权在哪个刚果？请评论', cta_kw='CODE', cta_line='预约15分钟免费通话',
  out=os.path.join(OUT, 'SmartLawyer_Two-Congos-Mining-Codes_ZH_15-12-2026_hugo.mp4'))

TEAM_T_EN = 'Smart Lawyer (legal) + First Business Group (on the ground)'
TEAM_T_FR = 'Smart Lawyer (juridique) + First Business Group (terrain)'
promo_en = dict(EN, model='SOLUTION_DOC', hold=1.08, slow=1.0,
  scene_time='Monday, 8 a.m.', scene_what='Your mining client calls.', doc_title='SUBCONTRACT', stamp='ENDED',
  pain1='The work was perfect.', pain2='The contract ends anyway.',
  big_ref='ARSP · 10/12/2026', big='213', big_label='subcontractors of one mine found not eligible',
  big_src='Sources: Actualite.cd, 11/12/2026 · The Rio Times, 12/12/2026',
  steps_title='3 checks before you sign with a mine',
  steps=[['Capital + head office', 'Read against article 6 of the subcontracting law'],
         ['Not eligible?', 'A compliant Congolese company, or a written exemption'],
         ['Your ARSP file', 'Ready with your mining client, before the contract']],
  team_title=TEAM_T_EN, team=[['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'On the ground', 'fbg_logo.png']],
  cta_pre='Comment', cta_kw='ARSP', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, 'SmartLawyer_PROMO_ARSP-Before-You-Sign_EN_15-12-2026_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_DOC', hold=1.08, slow=1.0,
  scene_time='Lundi, 8 h', scene_what='Votre client minier vous appelle.', doc_title='CONTRAT DE SOUS-TRAITANCE', stamp='ROMPU',
  pain1='Le travail était parfait.', pain2='Le contrat s’arrête quand même.',
  big_ref='ARSP · 10/12/2026', big='213', big_label='sous-traitants d’une seule mine jugés non éligibles',
  big_src='Sources : Actualite.cd, 11/12/2026 · The Rio Times, 12/12/2026',
  steps_title='3 vérifications avant de signer avec une mine',
  steps=[['Capital + siège', 'Lus face à l’article 6 de la loi sur la sous-traitance'],
         ['Non éligible ?', 'Une société de droit congolais conforme, ou une dérogation écrite'],
         ['Votre dossier ARSP', 'Prêt avec votre client minier, avant le contrat']],
  team_title=TEAM_T_FR, team=[['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Terrain', 'fbg_logo.png']],
  cta_pre='Commentez', cta_kw='ARSP', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, 'SmartLawyer_PROMO_ARSP-Avant-De-Signer_FR_15-12-2026_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump([fix(actu_en, False), fix(actu_fr, True)], open(os.path.join(here, 'example_daily_ACTU_15-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump([actu_zh], open(os.path.join(here, 'example_daily_ACTU_15-12-2026_ZH.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump([fix(promo_en, False), fix(promo_fr, True)], open(os.path.join(here, 'example_daily_PROMO_15-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
    print('ok')
