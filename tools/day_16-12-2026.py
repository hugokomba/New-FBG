"""Configs of 16/12/2026: actu '45 exporters held at customs' (ALERTE_ROUTE, EN/FR/ZH), promo immigration 'no-notice inspection'
(SOLUTION_SPLIT, EN/FR) and Wednesday proof video 'BEAC 35 -> 50 %' (PREUVE_BIG, EN/FR).
python3 day_16-12-2026.py OUTDIR -> example_daily_ACTU_16-12-2026.json, example_daily_ACTU_16-12-2026_ZH.json,
example_daily_PROMO_16-12-2026.json, example_daily_PREUVE_16-12-2026.json; then python3 make_day16.py <json>."""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
NB = '\xa0'
def nb(s, fr):
    s = re.sub(r'(\d) (days|jours|min|M\$|%)', lambda m: m.group(1) + NB + m.group(2), s)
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
D = '16-12-2026'
SRC_A = 'Reuters via Mining.com.au, 15/12/2026 · News.az, 15/12/2026'

actu_en = dict(EN, model='ALERTE_ROUTE', hold=1.15, slow=1.0, kicker='DRC · HAUT-KATANGA · CUSTOMS',
  headline='45 exporters held at customs', pin_a='Copper & cobalt mines', pin_b='Customs', big='45',
  big_label='copper and cobalt exporters held', date_chip='NOTICE OF 10/12/2026',
  notice_head='HAUT-KATANGA CUSTOMS · NOTICE OF 10/12/2026',
  notice_rows=[['Exports of 45 copper and cobalt companies: held', False], ['Reason given: “fuel use”', True],
               ['Until each company files documents with the province', False], ['No further detail given', True]],
  stamp='HELD', notice_src='Sources: ' + SRC_A,
  kut_title='Known · Unknown · To do',
  kut=[['KNOWN', 'The goods stay until the documents are filed'], ['UNKNOWN', 'The legal basis, and the end date'],
       ['TO DO', 'Exporters: fuel records ready. Buyers: reread delivery and force majeure clauses, notify in writing']],
  cta_pre='Is a shipment waiting? Comment', cta_kw='EXPORT', cta_line='for a free 15 min call',
  subs=dict(open='45 exportateurs de cuivre et de cobalt retenus en douane : avis du 10/12/2026.',
            notice='Douane du Haut-Katanga : exportations retenues pour « usage du carburant », jusqu’aux justificatifs. Sans autre détail.',
            kut='Sûr : la marchandise attend les justificatifs. Inconnu : la base légale et la date de fin. À faire : dossier carburant prêt ; acheteurs, relisez vos clauses.',
            cta='Une cargaison attend ? Commentez EXPORT pour 15 minutes offertes.'),
  out=os.path.join(OUT, f'SmartLawyer_45-Exporters-Held_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_ROUTE', hold=1.15, slow=1.0, kicker='RDC · HAUT-KATANGA · DOUANE',
  headline='45 exportateurs retenus en douane', pin_a='Mines de cuivre et de cobalt', pin_b='Douane', big='45',
  big_label='exportateurs de cuivre et de cobalt retenus', date_chip='AVIS DU 10/12/2026',
  notice_head='DOUANE DU HAUT-KATANGA · AVIS DU 10/12/2026',
  notice_rows=[['Exportations de 45 sociétés de cuivre et de cobalt : retenues', False], ['Motif : « usage du carburant »', True],
               ['Jusqu’à la remise de justificatifs à la province', False], ['Aucun autre détail', True]],
  stamp='RETENU', notice_src='Sources : ' + SRC_A,
  kut_title='Sûr · Inconnu · À faire',
  kut=[['SÛR', 'La marchandise reste jusqu’aux justificatifs'], ['INCONNU', 'La base légale, et la date de fin'],
       ['À FAIRE', 'Exportateurs : dossier carburant prêt. Acheteurs : relisez vos clauses de livraison et de force majeure, notifiez par écrit']],
  cta_pre='Une cargaison attend ? Commentez', cta_kw='EXPORT', cta_line='pour 15 minutes offertes',
  out=os.path.join(OUT, f'SmartLawyer_45-Exportateurs-Retenus_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_ROUTE', hold=1.05, slow=1.0, kicker='刚果（金） · 上加丹加省 · 海关',
  headline='45家出口商的货物被海关扣留', pin_a='铜钴矿山', pin_b='海关', big='45',
  big_label='家铜钴出口企业的货物被扣留', date_chip='2026年12月10日通知',
  notice_head='上加丹加省海关\n2026年12月10日通知',
  notice_rows=[['45家铜钴企业的出口货物：被扣留', False], ['给出的理由：“燃料使用”', True],
               ['直至每家企业向省级主管部门提交证明文件', False], ['未提供其他细节', True]],
  stamp='扣留', notice_src='来源：Reuters（经Mining.com.au），2026年12月15日 · News.az，2026年12月15日',
  kut_title='已知 · 未知 · 应做',
  kut=[['已知', '提交证明文件之前，货物留在海关'], ['未知', '法律依据及结束日期'],
       ['应做', '出口商：备好燃料采购与使用记录。买方：重读交付与不可抗力条款，并以书面形式通知']],
  cta_pre='您有货物在等待放行吗？请评论', cta_kw='EXPORT', cta_line='预约15分钟免费通话',
  out=os.path.join(OUT, f'SmartLawyer_45-Exporters-Held_ZH_{D}_hugo.mp4'))

TEAM_T_EN = 'Smart Lawyer (legal)\n+ First Business Group\n(on the ground)'
TEAM_T_FR = 'Smart Lawyer (juridique)\n+ First Business Group (terrain)'
TEAM_EN = [['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'On the ground', 'fbg_logo.png']]
TEAM_FR = [['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Terrain', 'fbg_logo.png']]
SRC_P = 'Ecofin, 15/04/2026 · actualite.cd, 12/04/2026'
promo_en = dict(EN, model='SOLUTION_SPLIT', hold=1.08, slow=1.0,
  before_chip='BEFORE', before='The labour inspector is at reception.', before_note='Your expat’s file is at head office.',
  after_chip='AFTER', after='The file is on site.', after_note='Three papers, ready to show.',
  law_title='No appointment.\nNo notice.',
  law_points=[['09/10/2025', 'Order No. 075: prior authorisation'], ['04/2026', 'No-notice inspections, every province'], ['Today', 'Ready on site?']],
  law_line='Employing a foreigner without prior authorisation is an offence.', law_src='Sources: ' + SRC_P,
  steps_title='3 papers per expat, on site',
  steps=[['Prior authorisation', 'For the job actually held'], ['The expat’s file', 'Contract, work card, residence papers that match the job'],
         ['Local-hiring policy', 'In writing']],
  team_title=TEAM_T_EN, team=TEAM_EN,
  cta_pre='Comment', cta_kw='VISA', cta_line='Free 15 min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_No-Notice-Inspection_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_SPLIT', hold=1.08, slow=1.0,
  before_chip='AVANT', before='L’inspecteur du travail est à l’accueil.', before_note='Le dossier de votre expatrié est au siège.',
  after_chip='APRÈS', after='Le dossier est sur site.', after_note='Trois papiers, prêts à montrer.',
  law_title='Pas de rendez-vous.\nPas de préavis.',
  law_points=[['09/10/2025', 'Arrêté n° 075 : autorisation préalable'], ['04/2026', 'Contrôles sans préavis, toutes provinces'], ['Aujourd’hui', 'Prêt sur site ?']],
  law_line='Employer un étranger sans autorisation préalable est une infraction.', law_src='Sources : ' + SRC_P,
  steps_title='3 papiers par expatrié,\nsur site',
  steps=[['Autorisation préalable', 'Pour le poste réellement occupé'], ['Le dossier de l’expatrié', 'Contrat, carte de travail, papiers de séjour conformes au poste'],
         ['Politique d’emploi local', 'Par écrit']],
  team_title=TEAM_T_FR, team=TEAM_FR,
  cta_pre='Commentez', cta_kw='VISA', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Controle-Sans-Preavis_FR_{D}_hugo.mp4'))

SRC_B = 'BEAC, 23/04/2026 · Africtelegraph, 28/04/2026'
preuve_en = dict(EN, model='PREUVE_BIG', hold=1.3, slow=1.15, kicker='CONGO-BRAZZAVILLE · OIL & MINING',
  hook='Exporting from Brazzaville in January? Read this first.', from_to=[35, 50],
  big_label='of extractive export earnings to bring home', big_sub='From 1 January 2027 · BEAC',
  bars_title='BEAC Instruction 001/GR/2026', bars=[['Today', 35, ''], ['From 1 January 2027', 50, ''], ['From 1 January 2028', 70, '']],
  bars_src='Rehabilitation funds excluded · Sources: ' + SRC_B,
  steps_title='Our order, before the first 2027 cargo',
  steps=[['Map every flow', 'Each export flow, and the account it lands in'], ['Read the contracts', 'Loans, offtake and prepayments, against the new rate'],
         ['Plan local treasury', 'With a licensed bank; document what is excluded, like rehabilitation funds']],
  steps_note='We know the roadblocks before you hit them, and we clear them.',
  team_title=TEAM_T_EN, team=TEAM_EN,
  cta_pre='Talk to us before you commit:', cta_kw='CALL', cta_line='Book a free 15 min call', cta_price='',
  out=os.path.join(OUT, f'SmartLawyer_PREUVE_BEAC-50-Percent_EN_{D}_hugo.mp4'))
preuve_fr = dict(FR, model='PREUVE_BIG', hold=1.3, slow=1.15, kicker='CONGO-BRAZZAVILLE · PÉTROLE ET MINES',
  hook='Vous exportez depuis Brazzaville en janvier ? Lisez d’abord ceci.', from_to=[35, 50],
  big_label='des recettes d’export extractives à rapatrier', big_sub='À partir du 1er janvier 2027 · BEAC',
  bars_title='Instruction BEAC 001/GR/2026', bars=[['Aujourd’hui', 35, ''], ['À partir du 1er janvier 2027', 50, ''], ['À partir du 1er janvier 2028', 70, '']],
  bars_src='Fonds de réhabilitation exclus · Sources : ' + SRC_B,
  steps_title='Notre ordre, avant la première cargaison de 2027',
  steps=[['Cartographier chaque flux', 'Chaque flux d’export, et le compte où il arrive'], ['Relire les contrats', 'Prêts, enlèvement et préfinancements, face au nouveau taux'],
         ['Organiser la trésorerie locale', 'Avec une banque agréée ; documenter ce qui est exclu, comme les fonds de réhabilitation']],
  steps_note='Nous connaissons les blocages avant que vous les rencontriez, et nous les neutralisons.',
  team_title=TEAM_T_FR, team=TEAM_FR,
  cta_pre='Parlez-nous avant de vous engager :', cta_kw='APPEL', cta_line='Appel gratuit de 15 min', cta_price='',
  out=os.path.join(OUT, f'SmartLawyer_PREUVE_BEAC-50-Pourcent_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump([fix(actu_en, False), fix(actu_fr, True)], open(os.path.join(here, f'example_daily_ACTU_{D}.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump([actu_zh], open(os.path.join(here, f'example_daily_ACTU_{D}_ZH.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump([fix(promo_en, False), fix(promo_fr, True)], open(os.path.join(here, f'example_daily_PROMO_{D}.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump([fix(preuve_en, False), fix(preuve_fr, True)], open(os.path.join(here, f'example_daily_PREUVE_{D}.json'), 'w'), ensure_ascii=False, indent=1)
    print('ok')
