"""Configs of 24/12/2026 (Videaste, Thursday run).
Investors of Fri 25/12/2026 (UAE + Qatar), Strategist's scripts of 24/12:
  A18 'Board-ready: the one-page memo we write before a Gulf board decides on the DRC' (map_open, opening (h))
  no. 11 'OHADA share transfers: the formality that delays DRC deals' (myth_open, opening (g)).
Actu of 24/12: draft law on arbitration and mediation validated 21-23/12/2026 (ALERTE_SPLIT, opening (f)).
Promo of 24/12: Dubai-Kinshasa, the Congolese exporter (SOLUTION_ASK, opening (a)).
python3 day_24-12-2026.py OUTDIR -> example_invest_25-12-2026.json, example_invest_25-12-2026_ZH.json,
example_daily_ACTU_24-12-2026.json, example_daily_ACTU_24-12-2026_ZH.json, example_daily_PROMO_24-12-2026.json
then python3 make_day24.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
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

# ============================== INVESTORS · 25/12/2026 · UAE + Qatar ==============================
DI = '25-12-2026'
SRC_A = 'actualite.cd, 23/12/2026 · Mediacongo, 22/12/2026'
# Investors 1 · A18 · board-ready memo · opening (h) route Dubai · Doha -> Kinshasa
V(('Board-Ready-One-Page', 'Pret-Pour-Le-Conseil'), DI, 'INVEST', 'tri',
  [['map_open', 4.4], ['ctx_big', 5.0], ['steps_outline', 8.6], ['gain_icons', 3.8], ['core_lines', 3.6], ['cta', 4.6]],
  dict(tag='DRC · OUR APPROACH · BOARD-READY', pins=['Dubai · Doha', 'Kinshasa'], q_size=84, q_y=1110,
       q='Your board meets on Monday. Is your DRC file ready?', q_sub='Fast decisions start with one clear page.',
       tgt_kicker='KINSHASA · DRAFT LAW', tgt_big='23/12/2026',
       tgt_text='A draft law on mediation and arbitration is validated.',
       tgt_note='No number, no calendar yet. A board must know what is in force and what is still a draft.',
       tgt_src='Sources: ' + SRC_A,
       steps_title='How we work',
       steps=[['Every approval, who signs it', 'Listed before your board meets'],
              ['Each fact: two sources, or open', 'Open items carry a re-check date'],
              ['One page for your board', 'In force · draft · still open']],
       gain_line='Your board decides with the risks on the table, not after the vote.',
       gain=['Risks visible', 'Clear vote', 'No surprise']),
  dict(tag='RDC · NOTRE APPROCHE · PRÊT POUR LE CONSEIL', pins=['Dubaï · Doha', 'Kinshasa'], q_size=84, q_y=1110,
       q='Votre conseil se réunit lundi. Votre dossier RDC est-il prêt ?', q_sub='Une décision rapide commence par une page claire.',
       tgt_kicker='KINSHASA · AVANT-PROJET DE LOI', tgt_big='23/12/2026',
       tgt_text='Un avant-projet de loi sur la médiation et l’arbitrage est validé.',
       tgt_note='Ni numéro, ni calendrier. Un conseil doit savoir ce qui est en vigueur et ce qui n’est qu’un projet.',
       tgt_src='Sources : ' + SRC_A,
       steps_title='Notre méthode',
       steps=[['Chaque autorisation, qui signe', 'Listée avant la réunion du conseil'],
              ['Chaque fait : deux sources', 'Sinon marqué « ouvert », avec sa date de revérification'],
              ['Une page pour le conseil', 'En vigueur · en projet · ouvert']],
       gain_line='Votre conseil décide avec les risques sur la table, pas après le vote.',
       gain=['Risques visibles', 'Vote éclairé', 'Aucune surprise']),
  dict(tag='刚果（金） · 我们的方法 · 董事会决策', pins=['迪拜 · 多哈', '金沙萨'], q_size=84, q_y=1110,
       q='您的董事会周一开会。您的刚果（金）项目材料准备好了吗？', q_sub='快速决策，始于一页清晰的说明。',
       tgt_kicker='金沙萨 · 法律草案', tgt_big='23/12/2026',
       tgt_text='一项关于调解与仲裁的法律草案已获审定。',
       tgt_note='尚无编号，也无时间表。董事会必须清楚哪些已经生效、哪些仍是草案。',
       tgt_src='来源：actualite.cd，2026年12月23日 · Mediacongo，2026年12月22日',
       steps_title='我们的方法',
       steps=[['列出每项审批及签发部门', '在董事会开会之前完成'],
              ['每个事实：两个来源，或标为待定', '待定事项注明复核日期'],
              ['为董事会准备一页说明', '已生效 · 草案 · 待定']],
       gain_line='您的董事会在投票之前就看清风险，而不是在投票之后。',
       gain=['风险可见', '投票有据', '没有意外']))

# Investors 2 · no. 11 · OHADA share transfers · opening (g) myth / reality
SRC_S = 'AUSCGIE, OHADA translation, 12/2016 · loidici, 07/09/2018'
SRC_S_FR = 'AUSCGIE, traduction OHADA, 12/2016 · loidici, 07/09/2018'
V(('OHADA-Share-Transfers', 'Cessions-De-Parts-OHADA'), DI, 'INVEST', 'arcs',
  [['myth_open', 5.0], ['ctx_cards', 5.0], ['step1', 2.8], ['step2', 2.8], ['step3', 2.8], ['gain_pills', 3.8], ['core_zoom', 3.4], ['cta', 4.6]],
  dict(tag='DRC · COMPANIES · SHARE TRANSFERS', myth_chip='MYTH', real_chip='REALITY',
       myth='“The deal is signed. The shares are mine.”',
       reality='An OHADA share sale binds third parties only once filed at the trade register.',
       myth_src='OHADA Uniform Act on companies, art. 317 to 319 (SARL)',
       cost_title='OHADA · SARL · ART. 317 & 319',
       costs=['Sale to an outsider needs partners holding 3/4 of the shares',
              'Unless the statutes say otherwise',
              'Binds third parties only after filing at the trade register'],
       cost_src='Sources: ' + SRC_S,
       steps_title='How we work',
       steps=[['The statutes first', 'Transfer clauses, pre-emption, approval'],
              ['Each consent, in writing', 'Collected before closing, not after'],
              ['Company notified, RCCM filed', 'So the transfer holds against third parties']],
       gain_title='WHAT YOU GAIN',
       gain_line='Ownership you can show a bank or a regulator.',
       gain=['Consents on file', 'Transfer registered', 'No surprise after closing']),
  dict(tag='RDC · SOCIÉTÉS · CESSIONS DE PARTS', myth_chip='IDÉE REÇUE', real_chip='RÉALITÉ',
       myth='« L’acte est signé. Les parts sont à moi. »',
       reality='En droit OHADA, une cession de parts n’est opposable aux tiers qu’après publicité au registre du commerce.',
       myth_src='Acte uniforme OHADA sur les sociétés, art. 317 à 319 (SARL)',
       cost_title='OHADA · SARL · ART. 317 ET 319',
       costs=['Cession à un tiers : accord des associés détenant les trois quarts des parts',
              'Sauf clause contraire des statuts',
              'Opposable aux tiers seulement après publicité au registre du commerce'],
       cost_src='Sources : ' + SRC_S_FR,
       steps_title='Notre méthode',
       steps=[['Les statuts d’abord', 'Clauses de cession, préemption, agrément'],
              ['Chaque accord, par écrit', 'Recueilli avant la signature finale, pas après'],
              ['Société notifiée, RCCM', 'Pour que la cession soit opposable aux tiers']],
       gain_title='CE QUE VOUS GAGNEZ',
       gain_line='Une propriété que vous pouvez montrer à une banque ou à un régulateur.',
       gain=['Accords au dossier', 'Cession inscrite', 'Aucune surprise ensuite']))

# ============================== ACTU · 24/12/2026 · draft law on arbitration and mediation ==============================
D = '24-12-2026'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
SRC_N = 'actualite.cd, 23/12/2026 · Mediacongo, 22/12/2026 · OHADA'
actu_en = dict(EN, model='ALERTE_SPLIT', hold=1.12, slow=1.0,
  kicker='DRC · ARBITRATION & MEDIATION',
  top_chip='DRAFT · 23/12/2026', top='Kinshasa is drafting a mediation law.', top_note='Validated by a Justice Ministry workshop. Not yet a law.',
  bot_chip='IN FORCE · 15/03/2018', bot='Your contracts are already covered.', bot_note='OHADA acts on arbitration and mediation apply in the DRC.',
  fx_kicker='BIBWA · 21–23/12/2026', fx_title='What the draft plans',
  facts=['A national body, created by decree', 'Centres opened on declaration', 'Next: the Government, then Parliament'],
  fx_src='Sources: actualite.cd, 23/12/2026 · Mediacongo, 22/12/2026',
  ex_text='No number. No calendar.', ex_stamp='NOT YET A LAW',
  dc_title='Three points',
  docs=['OHADA: in force since 15/03/2018', 'Signed agreement: can be made enforceable', 'Re-read your dispute clause'],
  cta_pre='Signed contracts in the DRC? Comment', cta_kw='CLAUSE', cta_line='for a free 15-min call',
  subs={'open': 'Kinshasa écrit une loi sur la médiation. Vos contrats sont déjà couverts : les actes OHADA s’appliquent depuis 2018.',
        'facts': 'Un organe national, des centres sur déclaration ; ensuite le Gouvernement, puis le Parlement.',
        'excl': 'Ni numéro, ni calendrier : pas encore une loi.',
        'docs': 'OHADA en vigueur depuis le 15/03/2018 ; un accord de médiation signé peut être rendu exécutoire ; relisez votre clause.',
        'cta': 'Commentez CLAUSE pour un appel gratuit de 15 minutes.'},
  out=os.path.join(OUT, f'SmartLawyer_Mediation-Draft-Law_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_SPLIT', hold=1.12, slow=1.0,
  kicker='RDC · ARBITRAGE ET MÉDIATION',
  top_chip='AVANT-PROJET · 23/12/2026', top='Kinshasa écrit une loi sur la médiation.', top_note='Validé par un atelier du ministère de la Justice. Pas encore une loi.',
  bot_chip='EN VIGUEUR · 15/03/2018', bot='Vos contrats sont déjà couverts.', bot_note='Les actes OHADA sur l’arbitrage et la médiation s’appliquent en RDC.',
  fx_kicker='BIBWA · 21–23/12/2026', fx_title='Ce que prévoit le texte',
  facts=['Un organe national, créé par décret', 'Des centres ouverts sur déclaration', 'Ensuite : le Gouvernement, puis le Parlement'],
  fx_src='Sources : actualite.cd, 23/12/2026 · Mediacongo, 22/12/2026',
  ex_text='Ni numéro. Ni calendrier.', ex_stamp='PAS ENCORE UNE LOI',
  dc_title='Trois points',
  docs=['OHADA : en vigueur depuis le 15/03/2018', 'Accord signé : peut être rendu exécutoire', 'Relisez votre clause de litige'],
  cta_pre='Contrats signés en RDC ? Commentez', cta_kw='CLAUSE', cta_line='pour un appel gratuit de 15 min',
  out=os.path.join(OUT, f'SmartLawyer_Avant-Projet-Mediation_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_SPLIT', hold=0.95, slow=1.0,
  kicker='刚果（金） · 仲裁与调解',
  top_chip='草案 · 23/12/2026', top='金沙萨正在起草调解法。', top_note='已由司法部研讨会审定，尚未成为法律。',
  bot_chip='已生效 · 15/03/2018', bot='您的合同已经受到保护。', bot_note='OHADA仲裁与调解统一法已在刚果（金）适用。',
  fx_kicker='比布瓦 · 2026年12月21日至23日', fx_title='草案的主要内容',
  facts=['设立一个国家机构，由法令创建', '调解中心经申报即可设立', '下一步：政府通过后提交议会'],
  fx_src='来源：actualite.cd，2026年12月23日 · Mediacongo，2026年12月22日',
  ex_text='尚无编号，也无时间表。', ex_stamp='尚未成为法律',
  dc_title='三个要点',
  docs=['OHADA：自2018年3月15日起生效', '签署的调解协议可以申请强制执行', '重读您合同中的争议解决条款'],
  cta_pre='在刚果（金）已签合同？请评论', cta_kw='CLAUSE', cta_line='预约15分钟免费通话',
  out=os.path.join(WOUT, f'SmartLawyer_Mediation-Draft-Law_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 24/12/2026 · Dubai-Kinshasa, the exporter ==============================
SRC_U = 'Sources: Khaleej Times · Gulf Today, 30/10/2026'
TEAM_EN = IC['EN']['team']; TEAM_FR = IC['FR']['team']
promo_en = dict(EN, model='SOLUTION_ASK', hold=1.06, slow=1.0,
  q='Selling to Dubai without a contract?', chat=[['Price OK. Ship next week?', False], ['Deal.', True]], tag='No contract',
  q_sub='Check three things first.',
  law_kicker='UAE–DRC CEPA', law_big='In force since 30/10/2026', law_note='Duties removed on most product lines',
  fig_big='$3.5 bn', fig_label='non-oil trade, 2025', fig_note='Your buyer will ask for papers.', fig_src=SRC_U,
  check_title='Before the first shipment',
  steps=[['Your company in order', 'Trade register (RCCM) and tax number in Kinshasa'],
         ['Your product checked', 'Its exact line in the agreement'],
         ['A written contract', 'Price, delivery, payment by bank']],
  team_title='Smart Lawyer (legal) + First Business Group (on the ground)', team=TEAM_EN,
  cta_pre='Comment', cta_kw='DUBAI', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Dubai-Exporter_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_ASK', hold=1.06, slow=1.0,
  q='Vous vendez à Dubaï sans contrat ?', chat=[['Prix OK. On expédie la semaine prochaine ?', False], ['D’accord.', True]], tag='Aucun contrat',
  q_sub='Vérifiez d’abord trois choses.',
  law_kicker='CEPA ÉMIRATS–RDC', law_big='En vigueur depuis le 30/10/2026', law_note='Droits supprimés sur la plupart des lignes de produits',
  fig_big='3,5\xa0Md$', fig_size=128, fig_label='d’échanges hors pétrole en 2025', fig_note='Votre acheteur vous demandera des papiers.',
  fig_src='Sources : Khaleej Times · Gulf Today, 30/10/2026',
  check_title='Avant la première expédition',
  steps=[['Votre société en règle', 'RCCM et numéro d’impôt à Kinshasa'],
         ['Votre produit vérifié', 'Sa ligne exacte dans l’accord'],
         ['Un contrat écrit', 'Prix, livraison, paiement par banque']],
  team_title='Smart Lawyer (juridique) + First Business Group (sur le terrain)', team=TEAM_FR,
  cta_pre='Commentez', cta_kw='DUBAI', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Dubai-Exportateur_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
