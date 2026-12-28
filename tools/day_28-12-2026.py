"""Configs of 28/12/2026 (Videaste, Monday run).
Investors of Tue 29/12/2026 (UAE + QATAR), Strategist scripts of 28/12:
  A22 "Before you extend credit: the registers we search in Kinshasa and Brazzaville" (myth_open, opening (g) myth / reality)
  no. 57 "Shipping to the DRC after 31 December? The inspection provider is changing" (gulf_map_open, opening (h) sea route).
Actu of 28/12: end of the BIVAC pre-shipment inspection contract on 31/12/2026, SGS selected (ALERTE_SPLIT2, opening (f)), keyword IMPORT.
Promo of 28/12: microfinance licence, lending vs collecting savings (SOLUTION_LAWCARD, opening (c) highlighted law summary), keyword MICRO.
python3 day_28-12-2026.py OUTDIR, then python3 make_day28.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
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



# ============================== INVESTORS · 29/12/2026 · UAE + QATAR ==============================
DI = '29-12-2026'
SRC_R = 'Sika Finance, 24/12/2026 · Africactu, 24/12/2026'
# Investors 1 · A22 · registers before credit · opening (g) myth / reality
V(('Registers-Before-Credit', 'Registres-Avant-Credit'), DI, 'INVEST', 'dots',
  [['myth_open', 5.2], ['ctx_cards', 5.2], ['steps_frise', 8.6], ['gain_center', 3.6], ['core_fade', 3.4], ['cta', 4.6]],
  dict(tag='DRC–CONGO · OUR APPROACH · TRADE FINANCE',
       myth='“It is on the register, so someone has checked it.”',
       reality='Brazzaville’s new register of pledges does not verify what is entered. We do.',
       myth_src='Congo, decree No. 2024-88, art. 6 · Africactu, 24/12/2026',
       cost_title='BRAZZAVILLE · ONLINE REGISTER · 22/12/2026',
       costs=['Equipment, vehicles, stock, receivables', 'Any lender can see what is already pledged',
              'Existing pledges: six months to be carried over'],
       cost_src='Sources: ' + SRC_R,
       steps_title='How we work',
       steps=[['What is already pledged', 'Trade registers in the DRC and Congo; in Brazzaville, the new register'],
              ['Your own security', 'Right register, right order. In Congo, the new register within 15 days'],
              ['What no register checks', 'We compare entries with contracts and invoices']],
       gain_line='Your board decides on one dated memo: free, pledged, still open.',
       gain=['Assets checked', 'Security in order', 'Open points dated']),
  dict(tag='RDC–CONGO · NOTRE APPROCHE · FINANCEMENT DU COMMERCE',
       myth='« C’est au registre, donc quelqu’un a vérifié. »',
       reality='Le nouveau registre des sûretés de Brazzaville ne vérifie pas ce qui y est saisi. Nous, si.',
       myth_src='Congo, décret n° 2024-88, art. 6 · Africactu, 24/12/2026',
       cost_title='BRAZZAVILLE · REGISTRE EN LIGNE · 22/12/2026',
       costs=['Matériel, véhicules, stocks, créances', 'Tout prêteur voit ce qui est déjà donné en garantie',
              'Sûretés existantes : six mois pour y être reprises'],
       cost_src='Sources : ' + SRC_R,
       steps_title='Notre méthode',
       steps=[['Ce qui est déjà engagé', 'RCCM en RDC et au Congo ; à Brazzaville, le nouveau registre'],
              ['Votre propre garantie', 'Bon registre, bon ordre. Au Congo, le nouveau registre sous 15 jours'],
              ['Ce qu’aucun registre ne vérifie', 'Nous comparons les inscriptions aux contrats et aux factures']],
       gain_line='Votre conseil décide sur une note datée : libre, engagé, encore ouvert.',
       gain=['Biens vérifiés', 'Garantie en ordre', 'Points ouverts datés']),
  dict(tag='刚果（金）–刚果（布） · 我们的方法 · 贸易融资',
       myth='“已经登记了，那肯定有人核实过。”',
       reality='布拉柴维尔新设的动产担保登记册，并不核实登记内容。我们来核实。',
       myth_src='刚果（布）第2024-88号法令第6条 · Africactu，2026年12月24日',
       cost_title='布拉柴维尔 · 在线登记册 · 22/12/2026',
       costs=['设备、车辆、库存、应收账款', '任何贷款方都能查到哪些资产已被抵押', '现有担保：须在六个月内转入登记'],
       cost_src='来源：Sika Finance · Africactu，2026年12月24日',
       steps_title='我们的工作方法',
       steps=[['哪些资产已被抵押', '刚果（金）和刚果（布）的商业登记册；布拉柴维尔的新登记册'],
              ['您自己的担保', '登记在正确的登记册，顺位正确；在刚果（布），15天内完成新登记册登记'],
              ['登记册不核实的内容', '我们将登记内容与合同和发票逐一比对']],
       gain_line='您的董事会依据一份注明日期的说明作决定：未抵押、已抵押、仍待明确。',
       gain=['资产已核查', '担保已到位', '待定事项有日期'], core='障碍未到，我们先知；\n障碍出现，我们清除。'), hold=1.12)

# Investors 2 · no. 57 · inspection provider changes on 31/12 · opening (h) sea route Dubai · Doha -> Matadi -> Kinshasa
SRC_B = 'Xtrafrica, 03/12/2026 · Actualite.cd, 24/12/2026'
V(('Inspection-Provider-Changes', 'Inspection-Change-De-Prestataire'), DI, 'INVEST', 'lines',
  [['gulf_map_open', 4.6], ['ctx_big', 4.8], ['steps_list', 8.6], ['gain_icons', 3.8], ['core_lines', 3.6], ['cta', 4.6]],
  dict(tag='DRC · TRADE · PRE-SHIPMENT INSPECTION', pins=['Dubai · Doha', 'Matadi', 'Kinshasa'],
       q='Shipping to the DRC in January? Who inspects your cargo now?', q_sub='A provider change is manageable when the file is ready first.',
       tgt_kicker='DRC · PRE-SHIPMENT INSPECTION', tgt_big='31/12/2026',
       tgt_text='BIVAC’s contract ends. SGS has been selected to take over.',
       tgt_note='The SGS start date has one public source so far. We confirm it on the Control Office’s own notice.',
       tgt_src='Sources: ' + SRC_B,
       steps_title='How we work',
       steps=[['Each order, its shipping date', 'Before or after 31 December'],
              ['The Control Office’s own notice', 'Read in full, not a forwarded message'],
              ['Pro forma, contract, payment', 'Aligned, with every open point dated']],
       gain_line='Your cargo leaves with a file that matches the rule of its date.',
       gain=['No surprise at the port', 'Documents aligned', 'Open points dated']),
  dict(tag='RDC · COMMERCE · INSPECTION AVANT EMBARQUEMENT', pins=['Dubaï · Doha', 'Matadi', 'Kinshasa'],
       q='Vous expédiez vers la RDC en janvier ? Qui inspecte votre cargaison ?', q_sub='Un changement de prestataire se gère quand le dossier est prêt avant.',
       tgt_kicker='RDC · INSPECTION AVANT EMBARQUEMENT', tgt_big='31/12/2026',
       tgt_text='Le contrat de BIVAC prend fin. SGS a été retenue pour la suite.',
       tgt_note='Démarrage de SGS : une seule source publique à ce jour. Nous le confirmons sur la note de l’OCC.',
       tgt_src='Sources : ' + SRC_B,
       steps_title='Notre méthode',
       steps=[['Chaque commande, sa date', 'Embarquement avant ou après le 31 décembre'],
              ['La note de l’OCC elle-même', 'Lue en entier, pas un message transféré'],
              ['Pro forma, contrat, paiement', 'Alignés, chaque point ouvert daté']],
       gain_line='Votre cargaison part avec un dossier conforme à la règle de sa date.',
       gain=['Aucune surprise au port', 'Documents alignés', 'Points ouverts datés']), hold=1.10)

# ============================== ACTU · 28/12/2026 · end of BIVAC, SGS selected ==============================
D = '28-12-2026'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
actu_en = dict(EN, model='ALERTE_SPLIT2', hold=1.12, slow=1.0, kicker='DRC · IMPORTS · PRE-SHIPMENT INSPECTION',
  top_chip='UNTIL 31/12/2026', top='BIVAC inspects your cargo.', top_note='Pre-shipment inspection contract with the DRC Control Office (OCC).',
  bot_chip='AFTER 31/12/2026', bot='The inspector changes.', bot_note='SGS has been selected to take over.',
  fx_kicker='3 DAYS LEFT', fx_title='What is confirmed',
  facts=['BIVAC’s contract ends on 31/12/2026', 'SGS selected as its successor', 'Files opened in December: check them'],
  fx_src='Sources: ' + SRC_B,
  dc_title='Three checks before you pay',
  docs=['Shipping date: before or after 31/12?', 'The OCC notice on the transition, not a rumour', 'Pro forma and file aligned with the new procedure'],
  cta_pre='Shipping in January? Comment', cta_kw='IMPORT', cta_line='for a free 15-min call',
  subs={'open': 'Jusqu’au 31/12/2026, BIVAC inspecte votre cargaison. Ensuite, l’inspecteur change : SGS a été retenue pour la suite.',
        'facts': 'Fin du contrat de BIVAC le 31/12/2026, SGS retenue ; dossiers ouverts en décembre : à vérifier.',
        'docs': 'Votre date d’embarquement ; la note de l’OCC sur la transition, pas une rumeur ; pro forma et dossier alignés.',
        'cta': 'Commentez IMPORT pour un appel gratuit de 15 minutes.'},
  out=os.path.join(OUT, f'SmartLawyer_BIVAC-Ends-SGS_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_SPLIT2', hold=1.12, slow=1.0, kicker='RDC · IMPORTATIONS · INSPECTION AVANT EMBARQUEMENT',
  top_chip='JUSQU’AU 31/12/2026', top='BIVAC inspecte votre cargaison.', top_note='Contrat d’inspection avant embarquement avec l’Office congolais de contrôle (OCC).',
  bot_chip='APRÈS LE 31/12/2026', bot='L’inspecteur change.', bot_note='SGS a été retenue pour la suite.',
  fx_kicker='J-3', fx_title='Ce qui est confirmé',
  facts=['Fin du contrat de BIVAC le 31/12/2026', 'SGS retenue pour lui succéder', 'Dossiers ouverts en décembre : à vérifier'],
  fx_src='Sources : ' + SRC_B,
  dc_title='Trois vérifications avant de payer',
  docs=['Date d’embarquement : avant ou après le 31/12 ?', 'La note de l’OCC sur la transition, pas une rumeur', 'Pro forma et dossier alignés sur la nouvelle procédure'],
  cta_pre='Vous expédiez en janvier ? Commentez', cta_kw='IMPORT', cta_line='pour 15 minutes offertes',
  out=os.path.join(OUT, f'SmartLawyer_Fin-BIVAC-SGS_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_SPLIT2', hold=0.95, slow=1.0, kicker='刚果（金） · 进口 · 装运前检验',
  top_chip='至 31/12/2026', top='由BIVAC检验您的货物。', top_note='与刚果（金）监管办公室（OCC）签订的装运前检验合同。',
  bot_chip='31/12/2026 之后', bot='检验机构将更换。', bot_note='SGS已被选定接替。',
  fx_kicker='还剩3天', fx_title='已确认的信息',
  facts=['BIVAC合同于12月31日到期', 'SGS被选定为接替机构', '12月开立的档案：请核查'],
  fx_src='来源：Xtrafrica，2026年12月3日 · Actualite.cd，2026年12月24日',
  dc_title='付款前的三项核查',
  docs=['装运日期：在12月31日之前还是之后？', '阅读OCC关于过渡期的通知，而非传言', '形式发票和档案与新程序保持一致'],
  cta_pre='1月发货？请评论', cta_kw='IMPORT', cta_line='预约15分钟免费通话',
  out=os.path.join(WOUT, f'SmartLawyer_BIVAC-Ends-SGS_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 28/12/2026 · microfinance: lending vs collecting savings ==============================
SRC_M = 'Sources: USAID, 10/2022 · Université William Booth, 2014'
TEAM_EN = IC['EN']['team']; TEAM_FR = IC['FR']['team']
promo_en = dict(EN, model='SOLUTION_LAWCARD', hold=1.06, slow=1.0,
  hook='Your clients want to deposit savings with you?', doc_head='DRC MICROFINANCE LAW No. 11/020 · SUMMARY',
  doc_lines=[['A micro-credit company lends,', False], ['but collects no public savings.', True],
             ['A microfinance company takes', False], ['savings and lends, BCC-licensed.', True]],
  tag='Check your category.', doc_src=SRC_M,
  law1='15/09/2011', law2='Law No. 11/020',
  law_note='Lending and taking savings are two different categories under DRC microfinance law.',
  steps_title='Before the first deposit:\n3 checks',
  steps=[['Your category today', 'Micro-credit: you lend, you do not collect savings'],
         ['The category for savings', 'Microfinance company, licensed by the BCC'],
         ['Your BCC file', 'And anti-money-laundering procedures, ready first']],
  team_title='Smart Lawyer (legal)\n+ First Business Group\n(on the ground)', team=TEAM_EN,
  cta_pre='Comment', cta_kw='MICRO', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Microfinance-Savings_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_LAWCARD', hold=1.06, slow=1.0,
  hook='Vos clients veulent déposer leur épargne chez vous ?', doc_head='LOI N° 11/020 SUR LA MICROFINANCE (RDC) · RÉSUMÉ',
  doc_lines=[['L’entreprise de microcrédit prête,', False], ['sans collecter l’épargne du public.', True],
             ['La société de microfinance collecte', False], ['l’épargne et prête, agréée par la BCC.', True]],
  tag='Vérifiez votre catégorie.', doc_src='Sources : USAID, 10/2022 · Université William Booth, 2014',
  law1='15/09/2011', law2='Loi n° 11/020',
  law_note='Prêter et collecter l’épargne : deux catégories différentes dans la loi congolaise sur la microfinance.',
  steps_title='Avant le premier dépôt :\n3 vérifications',
  steps=[['Votre catégorie aujourd’hui', 'Microcrédit : vous prêtez, sans collecter l’épargne'],
         ['La catégorie pour l’épargne', 'Société de microfinance, agréée par la BCC'],
         ['Votre dossier BCC', 'Et les procédures anti-blanchiment, prêts avant']],
  team_title='Smart Lawyer (juridique)\n+ First Business Group\n(sur le terrain)', team=TEAM_FR,
  cta_pre='Commentez', cta_kw='MICRO', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Microfinance-Epargne_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
