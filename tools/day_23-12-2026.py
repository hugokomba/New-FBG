"""Configs of 23/12/2026 (Videaste, Wednesday run).
Investors of Thu 24/12/2026 (United States), Strategist's scripts of 23/12:
  A17 'No published text? How we read a DRC measure before it stops your cargo' (q_open, opening (a))
  no. 23 'Critical minerals in the DRC: what US-backed investors must clear first' (law_open, opening (c)).
PREUVE of 23/12 (Hugo's order of 19/12): 'DRC Investment Code: first check which law applies' (myth_open, opening (g), navy).
Actu of 23/12: ARSP decision no. 044/ARSP/DG/2026 of 21/12/2026, 22 subcontractors (ALERTE_ROUTE, opening (h)).
Promo of 23/12: trademarks (SOLUTION_SIGN, opening (d)).
python3 day_23-12-2026.py OUTDIR -> example_invest_24-12-2026.json, example_invest_24-12-2026_ZH.json, example_daily_PREUVE_23-12-2026.json,
example_daily_ACTU_23-12-2026.json, example_daily_ACTU_23-12-2026_ZH.json, example_daily_PROMO_23-12-2026.json
then python3 make_day23.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
WOUT = os.path.join(OUT, 'wechat')
NB = '\xa0'
def nb(s, fr):
    s = re.sub(r'(\d) (days|jours|min|M\$|%|years|ans|milliard|billion)', lambda m: m.group(1) + NB + m.group(2), s)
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

# ============================== INVESTORS · 24/12/2026 · United States ==============================
DI = '24-12-2026'
SRC_C = 'MiningMX, 22/12/2026 · IndexBox, 22/12/2026'
# Investors 1 · A17 · unpublished measure · opening (a) direct question
V(('No-Published-Text', 'Mesure-Non-Publiee'), DI, 'INVEST', 'dots',
  [['q_open', 4.2], ['ctx_card', 5.4], ['steps_list', 8.6], ['gain_pills', 3.8], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='DRC · COPPER & COBALT · EXPORTS',
       q='What if a DRC rule stops your cargo before it’s published?', q_sub='It happened this month in Haut-Katanga.',
       date='10/12/2026', date_what='Haut-Katanga customs notice',
       ctx1='Exports of 45 copper and cobalt firms held over fuel use. No details given.',
       ctx2='By 22/12, at least 8 had been cleared.', ctx_src='Sources: ' + SRC_C,
       steps_title='How we work',
       steps=[['The measure, in writing', 'Which office, which date, which reference'],
              ['The file it targets, ready', 'Here: fuel purchases matched to fuel use'],
              ['The contracts it touches', 'Offtake, delay penalties, force majeure: re-read']],
       gain_line='You see the measure, its scope and your exposure before the next shipment.',
       gain=['Measure in writing', 'File ready', 'Exposure known']),
  dict(tag='RDC · CUIVRE ET COBALT · EXPORTATIONS',
       q='Et si une règle bloquait votre cargaison avant d’être publiée ?', q_sub='C’est arrivé ce mois-ci au Haut-Katanga.',
       date='10/12/2026', date_what='Avis de la douane du Haut-Katanga',
       ctx1='Exportations de 45 sociétés de cuivre et de cobalt retenues pour l’usage du carburant. Aucun détail donné.',
       ctx2='Au 22/12, au moins 8 étaient libérées.', ctx_src='Sources : ' + SRC_C,
       steps_title='Notre méthode',
       steps=[['La mesure, par écrit', 'Quel service, quelle date, quelle référence'],
              ['Le dossier visé, prêt', 'Ici : achats de carburant rapprochés de la consommation'],
              ['Les contrats concernés', 'Enlèvement, pénalités de retard, force majeure : relus']],
       gain_line='Vous voyez la mesure, sa portée et votre exposition avant la prochaine expédition.',
       gain=['Mesure par écrit', 'Dossier prêt', 'Exposition connue']),
  dict(tag='刚果（金） · 铜钴 · 出口',
       q='如果一项规定在公布之前就扣住了您的货物，怎么办？', q_sub='本月在上加丹加省就发生了。',
       date='10/12/2026', date_what='上加丹加省海关通知',
       ctx1='45家铜钴企业的出口因燃料使用问题被扣留。未说明具体细节。',
       ctx2='截至2026年12月22日，至少8家已获放行。', ctx_src='来源：MiningMX、IndexBox，2026年12月22日',
       steps_title='我们的方法',
       steps=[['书面取得该措施', '哪个部门、哪一天、什么文号'],
              ['提前备好所针对的材料', '此例：燃料采购与燃料消耗逐项核对'],
              ['重读受影响的合同', '包销、延误罚金、不可抗力条款']],
       gain_line='在下一批货物发运之前，您就清楚该措施、其范围和您的风险敞口。',
       gain=['措施有书面依据', '材料已备齐', '风险敞口清楚']))

# Investors 2 · no. 23 · critical minerals and US backing · opening (c) highlighted law extract
SRC_L = 'Norton Rose Fulbright, 02/2018 · S&P Global, 22/07/2026'
SRC_D = 'DFC, 05/12/2025 · Bloomberg, 06/12/2025'
V(('Critical-Minerals-US-Backing', 'Minerais-Critiques-Appui-US'), DI, 'INVEST', 'grad',
  [['law_open', 5.0], ['ctx_list', 5.2], ['steps_cards', 8.6], ['gain_center', 3.6], ['core_fade', 3.4], ['cta', 4.6]],
  dict(tag='DRC · CRITICAL MINERALS · US FINANCE',
       hook='US backing for a DRC mineral deal? Start with the title.',
       doc_head='DRC MINING CODE 2018 · STATE SHARE · SUMMARY',
       doc_lines=[['The State holds a share of', False], ['10%, free and non-dilutable,', True], ['in the mining company.', False]],
       law_src='Sources: ' + SRC_L,
       cost_title='US DFC · DEC. 2025',
       costs=['Interest in a Gécamines–Mercuria venture', 'Up to $1 billion for the Dilolo–Sakania railway', 'Letters of interest, not commitments'],
       cost_src='Sources: ' + SRC_D,
       steps_title='What we check first', steps_sub='Before US-backed money moves',
       steps=[['The title', 'Holder at the mining registry; a state partner’s rights'],
              ['The State’s 10% share', 'Built into the structure from day one'],
              ['Who is around the deal', 'ARSP-eligible subcontractors; intermediaries screened (FCPA)']],
       gain_line='A file your credit committee recognises.', gain=['Title checked', 'Structure ready', 'No surprise after closing']),
  dict(tag='RDC · MINERAIS CRITIQUES · FINANCEMENT US',
       hook='Un appui américain pour un projet minier en RDC ? Commencez par le titre.',
       doc_head='CODE MINIER RDC 2018 · PART DE L’ÉTAT · RÉSUMÉ',
       doc_lines=[['L’État détient dans la société minière', False], ['10 %, gratuits et non diluables,', True], ['du capital.', False]],
       law_src='Sources : ' + SRC_L,
       cost_title='DFC (USA) · DÉC. 2025',
       costs=['Intérêt pour une coentreprise Gécamines–Mercuria', 'Jusqu’à 1 milliard $ pour le rail Dilolo–Sakania', 'Des lettres d’intérêt, pas des engagements'],
       cost_src='Sources : ' + SRC_D,
       steps_title='Nos vérifications', steps_sub='Avant que l’argent ne bouge',
       steps=[['Le titre', 'Titulaire au cadastre minier ; droits d’un partenaire public'],
              ['La part de 10 % de l’État', 'Intégrée à la structure dès le départ'],
              ['Qui est autour du deal', 'Sous-traitants éligibles (ARSP) ; intermédiaires vérifiés (FCPA)']],
       gain_line='Un dossier que votre comité de crédit reconnaît.', gain=['Titre vérifié', 'Structure prête', 'Aucune surprise ensuite']))

# ============================== PREUVE · 23/12/2026 · Investment Code, which law first ==============================
D = '23-12-2026'
SRC_P = 'Leganet, Law 004/2002 · Aceris Law'
SRC_P_FR = 'Leganet, loi 004/2002 · Aceris Law'
SRC_R = 'AllAfrica, 14/11/2025 · Orishas Finance, 18/11/2025'
V(('Investment-Code-Which-Law', 'Investment-Code-Which-Law'), D, 'PREUVE', 'lines',
  [['myth_open', 4.8], ['ctx_big', 5.2], ['steps_frise', 9.0], ['ctx_cards', 4.6], ['gain_center', 4.4], ['core_zoom', 3.4], ['cta', 4.6]],
  dict(tag='DRC · INVESTMENT CODE · ILLUSTRATIVE SCENARIO', myth_chip='FIRST REFLEX', real_chip='FIRST QUESTION',
       myth='“Let’s get ANAPI approval.”', reality='Which law applies to the project?',
       myth_src='Illustrative scenario: a foreign infrastructure or energy group arrives in Kinshasa.',
       tgt_kicker='LAW 004/2002 · ARTICLE 3', tgt_big='5',
       tgt_text='sectors outside the 2002 Investment Code: mining, hydrocarbons, banking, insurance, trade',
       tgt_note='They have their own laws. A copy of the file still goes to ANAPI.', tgt_src='Sources: ' + SRC_P,
       steps_title='Our method, in order',
       steps=[['Which law governs the project', 'Established before anything is filed'],
              ['If the Code applies: the ANAPI file', 'One-stop shop, prepared before capital is committed'],
              ['After approval: obligations followed', 'Arts. 34 and 36: if approval is withdrawn, exempted taxes fall due, with penalties']],
       cost_title='WHAT REMAINS OPEN',
       costs=['A revision of the Code was launched in November 2025', 'No revised text published, as far as we have found', 'We work from the text in force'],
       cost_src='Sources: ' + SRC_R,
       gain_title='WHO READS YOUR FILE',
       gain_line='Hugo Komba has served on the State side.',
       gain=['Smart Lawyer · legal', 'FBG · on the ground', 'No privileged access']),
  dict(tag='RDC · ANAPI · SCÉNARIO ILLUSTRATIF', myth_chip='PREMIER RÉFLEXE', real_chip='PREMIÈRE QUESTION',
       myth='« Demandons l’agrément ANAPI. »', reality='Quelle loi s’applique au projet ?',
       myth_src='Scénario illustratif : un groupe étranger d’infrastructures ou d’énergie arrive à Kinshasa.',
       tgt_kicker='LOI 004/2002 · ARTICLE 3', tgt_big='5',
       tgt_text='secteurs hors du Code de 2002 : mines, hydrocarbures, banques, assurances, commerce',
       tgt_note='Ils ont leurs propres lois. Une copie du dossier va quand même à l’ANAPI.', tgt_src='Sources : ' + SRC_P_FR,
       steps_title='Notre méthode, dans l’ordre',
       steps=[['Quelle loi régit le projet', 'Établi avant tout dépôt'],
              ['Si le Code s’applique : le dossier ANAPI', 'Guichet unique, préparé avant d’engager le capital'],
              ['Après l’agrément : obligations suivies', 'Art. 34 et 36 : en cas de retrait, les impôts exonérés deviennent exigibles, avec pénalités']],
       cost_title='CE QUI RESTE INCERTAIN',
       costs=['Une révision du Code a été lancée en novembre 2025', 'Aucun texte révisé publié, à notre connaissance', 'Nous travaillons sur le texte en vigueur'],
       cost_src='Sources : ' + SRC_R,
       gain_title='QUI LIT VOTRE DOSSIER',
       gain_line='Hugo Komba a servi du côté de l’État.',
       gain=['Smart Lawyer · juridique', 'FBG · terrain', 'Aucun accès privilégié']),
  dest=PRV, hold=1.1)

# ============================== ACTU · 23/12/2026 · ARSP decision 044 ==============================
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
SRC_A = 'ARSP, 21/12/2026 · actualite.cd, 22/12/2026'
actu_en = dict(EN, model='ALERTE_ROUTE', hold=1.12, slow=1.0,
  kicker='DRC · MINING · SUBCONTRACTING', headline='One decision, 22 subcontracts to end',
  pin_a='Regulator (ARSP)', pin_b='MMG Kinsevere mine',
  big='22', big_label='subcontractors found ineligible', date_chip='21/12/2026',
  notice_head='ARSP · DECISION No. 044/ARSP/DG/2026',
  notice_rows=[['No new contracts, no renewals, no extensions', False], ['Current contracts: terminated', True],
               ['Removed from the supplier file until they regularise', False], ['Corrective plan: 30 days from notification', True]],
  stamp='ENDED', notice_src='Sources: ' + SRC_A,
  kut_title='Known · Unknown · To do',
  kut=[['KNOWN', '30 days for a corrective plan, then a follow-up inspection'],
       ['UNKNOWN', 'The legal article relied on, and any penalty'],
       ['TO DO', 'Mines: check each subcontractor’s ARSP status. Suppliers: file up to date']],
  cta_pre='Mine or supplier? Comment', cta_kw='ARSP', cta_line='for a free 15 min call',
  subs={'open': 'Une décision, 22 contrats de sous-traitance à rompre : décision de l’ARSP du 21/12/2026.',
        'notice': 'Plus de nouveau contrat ni de renouvellement, contrats en cours résiliés, plan correctif sous 30 jours.',
        'kut': 'Sûr : 30 jours, puis une inspection. Inconnu : l’article et les sanctions. À faire : vérifier chaque sous-traitant.',
        'cta': 'Mine ou fournisseur ? Commentez ARSP pour 15 minutes offertes.'},
  out=os.path.join(OUT, f'SmartLawyer_ARSP-22-Subcontracts_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_ROUTE', hold=1.12, slow=1.0,
  kicker='RDC · MINES · SOUS-TRAITANCE', headline='Une décision, 22 sous-traitants écartés',
  pin_a='Régulateur (ARSP)', pin_b='Mine MMG Kinsevere',
  big='22', big_label='sous-traitants jugés non éligibles', date_chip='21/12/2026',
  notice_head='ARSP · DÉCISION N° 044/ARSP/DG/2026',
  notice_rows=[['Plus de nouveau contrat, ni renouvellement, ni prorogation', False], ['Contrats en cours : résiliés', True],
               ['Retirés du fichier jusqu’à leur régularisation', False], ['Plan correctif : 30 jours après notification', True]],
  stamp='RÉSILIÉ', notice_src='Sources : ' + SRC_A,
  kut_title='Sûr · Inconnu · À faire',
  kut=[['SÛR', '30 jours pour un plan correctif, puis une inspection de suivi'],
       ['INCONNU', 'L’article de loi visé, et d’éventuelles sanctions'],
       ['À FAIRE', 'Mines : vérifier le statut ARSP de chaque sous-traitant. Fournisseurs : dossier à jour']],
  cta_pre='Mine ou fournisseur ? Commentez', cta_kw='ARSP', cta_line='pour un appel gratuit de 15 min',
  out=os.path.join(OUT, f'SmartLawyer_ARSP-22-Sous-Traitants_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_ROUTE', hold=0.95, slow=1.0,
  kicker='刚果（金） · 矿业 · 分包', headline='一项决定，22份分包合同须终止',
  pin_a='分包监管机构ARSP', pin_b='Kinsevere矿',
  big='22', big_label='家分包商被认定不合格', date_chip='21/12/2026',
  notice_head='分包监管机构ARSP · 第044/ARSP/DG/2026号决定',
  notice_rows=[['不得新签、续签或延长合同', False], ['现有合同：终止', True],
               ['在其合规之前从供应商名录中移除', False], ['整改计划：自通知起30天内', True]],
  stamp='终止', notice_src='来源：ARSP，2026年12月21日 · actualite.cd，2026年12月22日',
  kut_title='已知 · 未知 · 应做',
  kut=[['已知', '30天内提交整改计划，随后进行跟踪检查'],
       ['未知', '所依据的法律条款，以及可能的处罚'],
       ['应做', '矿企：核查每家分包商的ARSP资格。供应商：及时更新资格材料']],
  cta_pre='矿企或供应商？请评论', cta_kw='ARSP', cta_line='预约15分钟免费通话',
  out=os.path.join(WOUT, f'SmartLawyer_ARSP-22-Subcontracts_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 23/12/2026 · trademarks ==============================
SRC_M = 'WIPO, Bangui Agreement parties · WIPO Lex, Law 82-001'
promo_en = dict(EN, model='SOLUTION_SIGN', hold=1.06, slow=1.0,
  scene_time='Monday, 8 a.m.', scene_what='Your new sign goes up in Kinshasa.', sign_name='YOUR NAME',
  pain1='Your name is on the sign.', pain2='Is it yours?',
  tiles=['SIGN', 'TRUCK', 'APP'], tiles_line='The name is everywhere. The question: is it filed?',
  steps_title='Three steps, in order',
  steps=[['Search before you print', 'The name checked before anything is printed'],
         ['File in the DRC', 'Plus OAPI if you also sell in Brazzaville'],
         ['Watch and renew', 'Copies watched, renewal followed']],
  warn_head='WHERE KINSHASA AND BRAZZAVILLE DIFFER', warn_big='The DRC is not in OAPI', warn_note='Congo-Brazzaville is: one filing does not cover both banks.',
  team_title='Smart Lawyer (legal) + First Business Group (on the ground)', team=TEAM_EN,
  cta_pre='Comment', cta_kw='BRAND', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Trademark-Sign_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_SIGN', hold=1.06, slow=1.0,
  scene_time='Lundi, 8 h', scene_what='Votre nouvelle enseigne s’installe à Kinshasa.', sign_name='VOTRE NOM',
  pain1='Votre nom est sur l’enseigne.', pain2='Est-il à vous ?',
  tiles=['ENSEIGNE', 'CAMION', 'APPLI'], tiles_line='Le nom est partout. La question : est-il déposé ?',
  steps_title='Trois étapes, dans l’ordre',
  steps=[['Recherche d’abord', 'Le nom vérifié avant toute impression'],
         ['Dépôt en RDC', 'Et à l’OAPI si vous vendez aussi à Brazzaville'],
         ['Surveiller, renouveler', 'Copies surveillées, renouvellement suivi']],
  warn_head='LÀ OÙ KINSHASA ET BRAZZAVILLE DIFFÈRENT', warn_big='La RDC n’est pas membre de l’OAPI', warn_note='Le Congo-Brazzaville l’est : un seul dépôt ne couvre pas les deux rives.',
  team_title='Smart Lawyer (juridique) + First Business Group (sur le terrain)', team=TEAM_FR,
  cta_pre='Commentez', cta_kw='MARQUE', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Marque-Enseigne_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_PREUVE_{D}.json', PRV)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
