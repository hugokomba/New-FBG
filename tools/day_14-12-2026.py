"""Configs of 14/12/2026: actu Brazzaville Council of Ministers of 09/12/2026, three mining decisions (ALERTE_Q, EN/FR/ZH)
and promo microfinance licence (SOLUTION_LAW, EN/FR).
python3 day_14-12-2026.py OUTDIR -> writes example_daily_ACTU_14-12-2026.json, example_daily_ACTU_14-12-2026_ZH.json,
example_daily_PROMO_14-12-2026.json; then python3 make_day14.py <json> (VIDEO_LANG=ZH for the _ZH file)."""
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

actu_en = dict(EN, model='ALERTE_Q', hold=1.1, slow=1.0, kicker='CONGO-BRAZZAVILLE · MINING',
  q='Moving a permit to your own parent? In Congo, that takes a decree.',
  eq=[['PERMIT', 'w'], ['→', 'o'], ['PARENT', 'w'], ['=', 'o'], ['DECREE', 'r']], date='09/12/2026',
  council_kicker='COUNCIL OF MINISTERS', council_date='09/12/2026', council_line='Three mining decisions. Read them together.',
  src='Sources: SGG, 09/12/2026 · Ecomatin, 10-11/12/2026 · Sikafinance, 11/12/2026',
  check_chip='CHECK',
  decisions=[['Intragroup transfer = decree', 'Two potash permits (246 km² and 103 km²) moved from a local subsidiary to its own parent, by decree.', 'Choose your holding structure at signature, not later.'],
             ['No work → permit withdrawn', 'A phosphate permit: draft withdrawal decree after prolonged inactivity and a formal notice of 21/07/2026 left unanswered.', 'Document your work programme. Answer every notice in writing.'],
             ['New state mining company', 'SNMC: an OHADA public limited company that may operate alone or in partnership.', 'Know who may sit across the table.']],
  still_kicker='STILL OPEN', still=['Signature and publication of the decrees in the Official Journal', 'Legal remedies announced by the holder of the withdrawn permit'],
  cta_pre='Before you sign or restructure, comment', cta_kw='CONGO', cta_line='for a free 15-min call',
  subs=dict(open='Transférer un permis à votre propre maison mère ? Au Congo, il faut un décret.',
            council='Conseil des ministres du 09/12/2026 : trois décisions minières, à lire ensemble.',
            dec1='Deux permis de potasse transférés d’une filiale à sa maison mère, par décret. Choisissez la structure à la signature.',
            dec2='Projet de décret retirant un permis de phosphate après inactivité et mise en demeure sans réponse. Répondez par écrit.',
            dec3='SNMC : société anonyme OHADA qui pourra exploiter seule ou en partenariat.',
            still='Encore ouvert : signature et publication au Journal officiel ; recours annoncés.',
            cta='Commentez CONGO pour 15 minutes offertes.'),
  out=os.path.join(OUT, 'SmartLawyer_Brazzaville-Mining-Decisions_EN_14-12-2026_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_Q', hold=1.1, slow=1.0, kicker='CONGO-BRAZZAVILLE · MINES',
  q='Transférer un permis à votre propre maison mère ? Au Congo, il faut un décret.',
  eq=[['PERMIS', 'w'], ['→', 'o'], ['MAISON MÈRE', 'w'], ['=', 'o'], ['DÉCRET', 'r']], date='09/12/2026',
  council_kicker='CONSEIL DES MINISTRES', council_date='09/12/2026', council_line='Trois décisions minières. À lire ensemble.',
  src='Sources : SGG, 09/12/2026 · Ecomatin, 10-11/12/2026 · Sikafinance, 11/12/2026',
  check_chip='À VÉRIFIER',
  decisions=[['Transfert intragroupe = décret', 'Deux permis de potasse (246 km² et 103 km²) transférés d’une filiale locale à sa propre maison mère, par décret.', 'Choisissez votre structure de détention à la signature, pas après.'],
             ['Pas de travaux → permis retiré', 'Un permis de phosphate : projet de décret de retrait après une longue inactivité et une mise en demeure du 21/07/2026 restée sans effet.', 'Documentez vos travaux. Répondez par écrit à chaque mise en demeure.'],
             ['Nouvelle société minière d’État', 'SNMC : société anonyme OHADA qui pourra exploiter seule ou en partenariat.', 'Sachez qui peut être en face de vous.']],
  still_kicker='ENCORE OUVERT', still=['Signature et publication des décrets au Journal officiel', 'Recours annoncés par le titulaire du permis retiré'],
  cta_pre='Avant de signer ou de restructurer, commentez', cta_kw='CONGO', cta_line='pour 15 minutes offertes',
  out=os.path.join(OUT, 'SmartLawyer_Brazzaville-Decisions-Minieres_FR_14-12-2026_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_Q', hold=1.1, slow=1.0, kicker='刚果（布） · 矿业',
  q='想把矿权转给自己的母公司？在刚果（布），这需要一项法令。',
  eq=[['矿权', 'w'], ['→', 'o'], ['母公司', 'w'], ['=', 'o'], ['法令', 'r']], date='09/12/2026',
  council_kicker='部长会议', council_date='09/12/2026', council_line='三项矿业决定，需合并解读。',
  src='来源：SGG，2026年12月9日 · Ecomatin，2026年12月10日至11日 · Sikafinance，2026年12月11日',
  check_chip='核查要点',
  decisions=[['集团内部转让 = 法令', '两个钾盐勘探许可证（246平方公里和103平方公里）通过法令从当地子公司转给其母公司。', '签约时就确定持股结构，而非事后。'],
             ['不开展工作 → 撤销许可证', '一个磷酸盐开采许可证：因长期未开展工作、2026年7月21日的正式催告未获回应，政府通过撤销法令草案。', '记录工作计划，书面回复每一份催告。'],
             ['新的国有矿业公司', 'SNMC：一家OHADA股份有限公司，可独立开采或以合作方式开采。', '了解谁可能坐在谈判桌对面。']],
  still_kicker='尚待确认', still=['法令的签署及在《政府公报》上的公布', '被撤销许可证的持有人宣布将寻求法律救济'],
  cta_pre='签约或重组之前，请评论', cta_kw='CONGO', cta_line='获取15分钟免费咨询',
  out=os.path.join(OUT, 'SmartLawyer_Brazzaville-Mining-Decisions_ZH_14-12-2026_hugo.mp4'))

TEAM_EN = [['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'Market access · on site\nGovernment relations', 'fbg_logo.png']]
TEAM_FR = [['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Accès au marché · terrain\nRelations gouvernementales', 'fbg_logo.png']]
promo_en = dict(EN, model='SOLUTION_LAW', hold=1.05, slow=1.0,
  pain='Your microfinance file can fail on page one: the category.',
  doc_head='DRC · LAW 11/020 OF 15/09/2011 · SUMMARY',
  doc_lines=[['Micro-credit companies:', True], ['lend, without taking public savings.', False], ['Microfinance companies:', True], ['take savings and lend.', False]],
  wrong='Wrong category?', src='Law 11/020 as cited by: Memoire Online, 02/2019 · ULPGL Goma, 08/2021',
  cmp_title='Two different licences', cmp=[['Credit only', 'Lends. No public savings.'], ['Credit + savings', 'Takes savings and lends.']],
  cmp_note='Your activity decides your category.',
  steps_title='Three steps, in order', tab='STEP',
  steps=[['The right category', 'Lend only, lend and take savings, or a cooperative'],
         ['A file the Central Bank can trust', 'Shareholders, managers, governance, credit policy'],
         ['Anti-money laundering first', 'Procedures and reporting ready before the first loan']],
  team_title='Smart Lawyer (legal) + First Business Group (on the ground)', team=TEAM_EN,
  cta_pre='Comment', cta_kw='MICRO', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, 'SmartLawyer_PROMO_Microfinance-Licence_EN_14-12-2026_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_LAW', hold=1.05, slow=1.0,
  pain='Votre dossier de microfinance peut échouer dès la page 1 : la catégorie.',
  doc_head='RDC · LOI 11/020 DU 15/09/2011 · RÉSUMÉ',
  doc_lines=[['Entreprises de microcrédit :', True], ['elles prêtent, sans collecter l’épargne du public.', False], ['Sociétés de microfinance :', True], ['elles collectent l’épargne et prêtent.', False]],
  wrong='Mauvaise catégorie ?', src='Loi 11/020 citée par : Memoire Online, 02/2019 · ULPGL Goma, 08/2021',
  cmp_title='Deux statuts différents', cmp=[['Crédit seul', 'Prête. Pas d’épargne du public.'], ['Crédit + épargne', 'Collecte l’épargne et prête.']],
  cmp_note='Votre activité décide de votre catégorie.',
  steps_title='Trois étapes, dans l’ordre', tab='ÉTAPE',
  steps=[['La bonne catégorie', 'Prêter seulement, prêter et collecter, ou une coopérative'],
         ['Un dossier crédible pour la BCC', 'Actionnaires, dirigeants, gouvernance, politique de crédit'],
         ['L’anti-blanchiment d’abord', 'Procédures et reporting prêts avant le premier crédit']],
  team_title='Smart Lawyer (juridique) + First Business Group (sur le terrain)', team=TEAM_FR,
  cta_pre='Commentez', cta_kw='MICRO', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, 'SmartLawyer_PROMO_Microfinance-Agrement_FR_14-12-2026_hugo.mp4'))

HERE = os.path.dirname(os.path.abspath(__file__))
json.dump([fix(actu_en, False), fix(actu_fr, True)], open(os.path.join(HERE, 'example_daily_ACTU_14-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
json.dump([actu_zh], open(os.path.join(HERE, 'example_daily_ACTU_14-12-2026_ZH.json'), 'w'), ensure_ascii=False, indent=1)
json.dump([fix(promo_en, False), fix(promo_fr, True)], open(os.path.join(HERE, 'example_daily_PROMO_14-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
print('ok')
