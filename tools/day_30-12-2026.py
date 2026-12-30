"""Configs of 30/12/2026 (Videaste, Wednesday run).
Investors of Thu 31/12/2026 (UNITED STATES), Strategist scripts of 30/12:
  A24 "Critical minerals are an FCPA priority: how we keep every DRC payment on paper" (split_open, opening (f) before / after)
  no. 62 "Shipping to the DRC in 2027? One platform for your FERI" (dl_open, opening (e) deadline).
Actu of 30/12: SYGREM, FERI / FERE / AD and their fees move to one OGEFREM platform in January 2027 (ALERTE_Q2, opening (a)), keyword FERI.
Promo of 30/12: immigration, a mixed team to Brazzaville (SOLUTION_CROSS, opening (h) map), keyword VISA.
PREUVE of 30/12 (navy, Hugo's order of 19/12): one team, three passports (scene_open, opening (d) concrete scene).
python3 day_30-12-2026.py OUTDIR, then python3 make_day30.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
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

# ============================== INVESTORS · 31/12/2026 · UNITED STATES ==============================
DI = '31-12-2026'
SRC_F = 'Norton Rose Fulbright, 06/2025 · Latham & Watkins, 18/06/2025'
# Investors 1 · A24 · FCPA and critical minerals · opening (f) before / after
V(('FCPA-Every-Payment-On-Paper', 'FCPA-Chaque-Paiement-Trace'), DI, 'INVEST', 'arcs',
  [['split_open', 4.8], ['ctx_big', 5.0], ['steps_cards', 8.6], ['gain_checks', 3.8], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='DRC · CRITICAL MINERALS · OUR APPROACH',
       top_chip='YOUR BOARD ASKS', top='Where did every dollar go?', top_note='Investing in DRC minerals means showing it.',
       bot_chip='WHAT WE SHOW', bot='One file per payment.', bot_note='The text, the account, the receipt.',
       tgt_kicker='US DOJ · FCPA GUIDELINES', tgt_big='09/06/2025',
       tgt_text='Critical minerals are named among national-security priorities.',
       tgt_note='The FCPA is still enforced. The guidelines steer enforcement; the law is unchanged.', tgt_src='Sources: ' + SRC_F,
       steps_title='How we work', steps_sub='Before a payment leaves',
       steps=[['Each official fee', 'The text that sets it, and the official account it is paid to'],
              ['Each intermediary', 'Who owns it, its written mandate, what it is paid for'],
              ['One file per payment', 'Amount, payee, receipt']],
       gain_line='Your compliance team signs off on facts, not on trust.',
       gain=['Fees traced', 'Intermediaries known', 'Receipts filed']),
  dict(tag='RDC · MINERAIS CRITIQUES · NOTRE APPROCHE',
       top_chip='VOTRE CONSEIL DEMANDE', top='Où est allé chaque dollar ?', top_note='Investir dans les minerais de RDC, c’est pouvoir le montrer.',
       bot_chip='CE QUE NOUS MONTRONS', bot='Un dossier par paiement.', bot_note='Le texte, le compte, le reçu.',
       tgt_kicker='DOJ AMÉRICAIN · LIGNES DIRECTRICES FCPA', tgt_big='09/06/2025',
       tgt_text='Les minerais critiques figurent parmi les priorités de sécurité nationale.',
       tgt_note='Le FCPA reste appliqué. Les lignes directrices orientent les poursuites ; la loi ne change pas.', tgt_src='Sources : ' + SRC_F,
       steps_title='Notre méthode', steps_sub='Avant qu’un paiement ne parte',
       steps=[['Chaque redevance officielle', 'Le texte qui la fixe, et le compte officiel où elle est payée'],
              ['Chaque intermédiaire', 'Qui le détient, son mandat écrit, ce pour quoi il est payé'],
              ['Un dossier par paiement', 'Montant, bénéficiaire, reçu']],
       gain_line='Votre équipe conformité valide des faits, pas une confiance.',
       gain=['Redevances tracées', 'Intermédiaires connus', 'Reçus classés']),
  dict(tag='刚果（金） · 关键矿产 · 我们的方法',
       top_chip='您的董事会会问', top='每一美元都去了哪里？', top_note='投资刚果（金）矿产，就要能说清楚。',
       bot_chip='我们提供的', bot='每笔付款一份档案。', bot_note='依据文本、收款账户、收据。',
       tgt_kicker='美国司法部 · FCPA执法指引', tgt_big='09/06/2025',
       tgt_text='关键矿产被列入国家安全优先事项。',
       tgt_note='FCPA仍在执行。指引影响执法方向，法律本身不变。', tgt_src='来源：Norton Rose Fulbright，2025年6月 · Latham & Watkins，2025年6月18日',
       steps_title='我们的工作方法', steps_sub='付款发出之前',
       steps=[['每一项官方收费', '规定它的文本，以及收款的官方账户'],
              ['每一个中间方', '归谁所有、书面授权、收费事由'],
              ['每笔付款一份档案', '金额、收款方、收据']],
       gain_line='您的合规团队依据事实批准，而不是依据信任。',
       gain=['收费可追溯', '中间方已核实', '收据已归档'], core='障碍未到，我们先知；\n障碍出现，我们清除。'), hold=1.12)

# Investors 2 · no. 62 · SYGREM, FERI / FERE / AD in January 2027 · opening (e) deadline
SRC_S = 'Le Potentiel, 28/12/2026 (OGEFREM notice of 11/12/2026) · Mediacongo, 26/11/2026'
SRC_S_FR = 'Le Potentiel, 28/12/2026 (avis de l’OGEFREM du 11/12/2026) · Mediacongo, 26/11/2026'
SRC_S2 = 'Mediacongo, 26/11/2026 · AllAfrica, 02/09/2026 · Le Potentiel, 28/12/2026'
V(('FERI-One-Platform-2027', 'FERI-Une-Plateforme-2027'), DI, 'INVEST', 'lines',
  [['dl_open', 5.0], ['ctx_cards', 4.8], ['steps_frise', 8.8], ['gain_center', 3.8], ['core_zoom', 3.6], ['cta', 4.6]],
  dict(tag='DRC · TRADE · IMPORT & EXPORT',
       dl_kicker='Shipping equipment to a DRC project in 2027? Check your FERI first.', dl_big='JAN.', dl_unit='2027', dl_size=290,
       dl_text='New FERI, FERE and AD, and their fees: one platform, SYGREM.',
       today_frac=.95, tl_start='Notice · 11/12/2026', tl_end='January 2027', tl_today='Today', dl_src='Sources: ' + SRC_S,
       cost_title='WHAT THE SOURCES SAY',
       costs=['FERI: import · FERE: export · AD: destination certificate', 'Fees paid to OGEFREM’s own accounts, not through a third party',
              'Still to confirm: files opened before January'],
       cost_src='Sources: ' + SRC_S2,
       steps_title='What we check',
       steps=[['Shipper and forwarder', 'Set up on the platform, before booking'],
              ['The right form for each flow', 'Import, export, destination'],
              ['Every fee', 'To an OGEFREM account, receipt in the file']],
       gain_line='Your cargo file matches on arrival.',
       gain=['No surprise at the port', 'The right form', 'Every receipt filed']),
  dict(tag='RDC · COMMERCE · IMPORT & EXPORT',
       dl_kicker='Vous livrez un projet en RDC en 2027 ? Vérifiez d’abord votre FERI.', dl_big='JANV.', dl_unit='2027', dl_size=270,
       dl_text='Nouvelles FERI, FERE et AD, et leurs redevances : une plateforme, SYGREM.',
       today_frac=.95, tl_start='Avis · 11/12/2026', tl_end='Janvier 2027', tl_today='Aujourd’hui', dl_src='Sources : ' + SRC_S_FR,
       cost_title='CE QUE DISENT LES SOURCES',
       costs=['FERI : import · FERE : export · AD : attestation de destination', 'Redevances sur les comptes de l’OGEFREM, sans passer par un tiers',
              'À confirmer : les dossiers ouverts avant janvier'],
       cost_src='Sources : ' + SRC_S2,
       steps_title='Nos vérifications',
       steps=[['Chargeur et transitaire', 'Prêts sur la plateforme, avant la réservation'],
              ['La bonne fiche pour chaque flux', 'Import, export, destination'],
              ['Chaque redevance', 'Sur un compte de l’OGEFREM, reçu au dossier']],
       gain_line='Votre dossier cargo concorde à l’arrivée.',
       gain=['Pas de surprise au port', 'La bonne fiche', 'Chaque reçu classé']), hold=1.12)

# ============================== ACTU · 30/12/2026 · SYGREM, who do you pay for your FERI ==============================
D = '30-12-2026'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
actu_en = dict(EN, model='ALERTE_Q2', hold=1.12, slow=1.0, kicker='DRC · IMPORT & EXPORT · OGEFREM',
  q='Who exactly are you paying for your FERI?',
  eq=[['FERI · FERE · AD', 'w'], ['↓', 'o'], ['SYGREM', 'r'], ['↓', 'o'], ['OGEFREM ACCOUNT', 'g']], date='FROM JANUARY 2027',
  council_kicker='OGEFREM notice of 11/12/2026', council_date='JAN. 2027',
  council_line='Import and export forms, and their fees, move to one platform: SYGREM', src='Sources: ' + SRC_S,
  check_chip='WHAT TO DO',
  decisions=[['FERI · FERE · AD on SYGREM', 'New import (FERI), export (FERE) and destination certificates (AD) go through the platform.',
              'Smart Lawyer checks which form each flow needs.'],
             ['Is your forwarder ready?', 'Ask today whether your file is set up on the platform.',
              'First Business Group follows it on the ground.'],
             ['The fee goes to OGEFREM', 'Paid to OGEFREM’s own account. Never to a middleman.',
              'Keep the receipt in the file.']],
  still_kicker='STILL OPEN', still=['Files opened before January', 'Fee amounts: not in the pages we read'],
  cta_pre='Import or export? Comment', cta_kw='FERI', cta_line='for a free 15-min call',
  subs=dict(open='Vous payez votre FERI à qui, exactement ? En janvier 2027 : SYGREM, et le compte de l’OGEFREM.',
            council='Avis de l’OGEFREM du 11/12/2026 : fiches d’import et d’export, et leurs redevances, sur une seule plateforme.',
            dec1='Les nouvelles FERI, FERE et attestations de destination passent par SYGREM.',
            dec2='Demandez dès aujourd’hui à votre transitaire si votre dossier est prêt sur la plateforme.',
            dec3='La redevance va sur le compte de l’OGEFREM. Jamais chez un intermédiaire.',
            still='Encore ouvert : les dossiers ouverts avant janvier, et les montants.',
            cta='Import ou export ? Commentez FERI pour 15 minutes offertes.'),
  out=os.path.join(OUT, f'SmartLawyer_SYGREM-FERI-January_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_Q2', hold=1.12, slow=1.0, kicker='RDC · IMPORT & EXPORT · OGEFREM',
  q='Vous payez votre FERI à qui, exactement ?',
  eq=[['FERI · FERE · AD', 'w'], ['↓', 'o'], ['SYGREM', 'r'], ['↓', 'o'], ['COMPTE OGEFREM', 'g']], date='DÈS JANVIER 2027',
  council_kicker='Avis de l’OGEFREM du 11/12/2026', council_date='JANV. 2027',
  council_line='Fiches d’import et d’export, et leurs redevances, sur une seule plateforme : SYGREM', src='Sources : ' + SRC_S_FR,
  check_chip='À FAIRE',
  decisions=[['FERI · FERE · AD sur SYGREM', 'Les nouvelles FERI (import), FERE (export) et attestations de destination (AD) passent par la plateforme.',
              'Smart Lawyer vérifie la fiche qu’exige chaque flux.'],
             ['Votre transitaire est-il prêt ?', 'Demandez dès aujourd’hui si votre dossier est prêt sur la plateforme.',
              'First Business Group suit le dossier sur le terrain.'],
             ['La redevance va à l’OGEFREM', 'Sur le compte de l’OGEFREM. Jamais chez un intermédiaire.',
              'Gardez le reçu au dossier.']],
  still_kicker='ENCORE OUVERT', still=['Les dossiers ouverts avant janvier', 'Les montants : absents des pages lues'],
  cta_pre='Import ou export ? Commentez', cta_kw='FERI', cta_line='pour 15 minutes offertes',
  out=os.path.join(OUT, f'SmartLawyer_SYGREM-FERI-Janvier_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_Q2', hold=1.08, slow=1.0, kicker='刚果（金） · 进出口 · OGEFREM',
  q='您的FERI费用，究竟付给了谁？',
  eq=[['FERI · FERE · AD', 'w'], ['↓', 'o'], ['SYGREM平台', 'r'], ['↓', 'o'], ['OGEFREM账户', 'g']], date='2027年1月起',
  council_kicker='刚果（金）货运管理局OGEFREM 2026年12月11日公告', council_date='2027年1月',
  council_line='进出口单证及其费用，统一通过一个平台：SYGREM', src='来源：Le Potentiel，2026年12月28日（OGEFREM 2026年12月11日公告） · Mediacongo，2026年11月26日',
  check_chip='该怎么做',
  decisions=[['FERI · FERE · AD 通过SYGREM', '新的进口单证（FERI）、出口单证（FERE）和目的地证明（AD）均通过该平台办理。',
              'Smart Lawyer核实每类货物流向所需的单证。'],
             ['您的货代准备好了吗？', '今天就询问：您的档案是否已在平台上设置完毕。',
              'First Business Group在当地跟进。'],
             ['费用付给OGEFREM', '付入OGEFREM自己的账户，绝不经过中间人。',
              '收据存入档案。']],
  still_kicker='仍待明确', still=['1月之前已开立的档案', '费用金额：所读页面未公布'],
  cta_pre='进口还是出口？请评论', cta_kw='FERI', cta_line='预约15分钟免费通话',
  out=os.path.join(WOUT, f'SmartLawyer_SYGREM-FERI-January_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 30/12/2026 · immigration, a mixed team to Brazzaville ==============================
SRC_V = 'Les Dépêches de Brazzaville via AllAfrica, 29/12/2026 · Journal de Brazza, 29/12/2026'
promo_en = dict(EN, model='SOLUTION_CROSS', hold=1.06, slow=1.0,
  hook='Three colleagues, one trip, three different papers.', north='BRAZZAVILLE', south='KINSHASA',
  passports=[['Congolese', 'No visa + ETA', True], ['Cameroonian', 'No visa + ETA', True], ['French', 'e-Visa', False]],
  open_note='Working there? Separate papers.', open_src='From 01/01/2027 · Sources: ' + SRC_V,
  rule_kicker='DECREE ADOPTED 28/12/2026', rule_big='e-Visa + ETA',
  rule_text='Africans: no visa, online check. Others: e-Visa.', src='Law No. 23-2026 · Sources: ' + SRC_V,
  steps_title='Passport by passport:\n3 checks',
  steps=[['African nationals', 'No visa, but the online ETA before the flight'],
         ['Other nationals', 'The e-Visa, applied for online'],
         ['Work assignment', 'Work papers checked separately. Entering is not working.']],
  team_title='Smart Lawyer (legal)\n+ First Business Group\n(on the ground)', team=IC['EN']['team'],
  cta_pre='Comment', cta_kw='VISA', cta_line='Free 15-min consultation', cta_price='Price on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Mixed-Team-Brazzaville_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_CROSS', hold=1.06, slow=1.0,
  hook='Trois collègues, un voyage, trois papiers différents.', north='BRAZZAVILLE', south='KINSHASA',
  passports=[['Congolais', 'Sans visa + ETA', True], ['Camerounais', 'Sans visa + ETA', True], ['Français', 'e-Visa', False]],
  open_note='Y travailler ? Papiers à part.', open_src='Au 01/01/2027 · Sources : ' + SRC_V,
  rule_kicker='DÉCRET ADOPTÉ LE 28/12/2026', rule_big='e-Visa + ETA',
  rule_text='Africains : sans visa, contrôle en ligne. Autres : e-Visa.', src='Loi n° 23-2026 · Sources : ' + SRC_V,
  steps_title='Passeport par passeport :\n3 vérifications',
  steps=[['Ressortissants africains', 'Sans visa, mais l’ETA en ligne avant le vol'],
         ['Autres nationalités', 'L’e-Visa, demandé en ligne'],
         ['Mission de travail', 'Papiers de travail vérifiés à part. Entrer n’est pas travailler.']],
  team_title='Smart Lawyer (juridique)\n+ First Business Group\n(sur le terrain)', team=IC['FR']['team'],
  cta_pre='Commentez', cta_kw='VISA', cta_line='Consultation gratuite de 15 min', cta_price='Prix sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Equipe-Mixte-Brazzaville_FR_{D}_hugo.mp4'))

# ============================== PREUVE · 30/12/2026 · one team, three passports (navy, invest engine) ==============================
V(('One-Team-Three-Passports', 'Une-Equipe-Trois-Passeports'), D, 'PREUVE', 'dots',
  [['scene_pass', 5.2], ['ctx_big', 5.0], ['steps_list', 8.8], ['ctx_list', 4.2], ['gain_pills', 3.8], ['core_lines', 3.6], ['cta', 4.6]],
  dict(tag='CONGO · MOBILITY · ILLUSTRATIVE SCENARIO',
       scene=[['Monday, 4 January, Kinshasa.', G, 'Bold', 50], ['Your team flies to Brazzaville.', I, 'Black', 80],
              ['Three passports.', I, 'ExtraBold', 62], ['Three different papers.', G, 'Black', 74]],
       scene_first=2, scene_src='Illustrative scenario · Sources: ' + SRC_V,
       passports=[['Traveller 1', 'No visa + ETA', True], ['Traveller 2', 'No visa + ETA', True], ['Traveller 3', 'e-Visa', False]],
       tgt_kicker='CONGO · LAW No. 23-2026 OF 26/12/2026', tgt_big='01/01/2027',
       tgt_text='Entry split by nationality: no visa for Africans, with an online check; e-Visa for others.',
       tgt_note='The e-Visa and ETA decree was adopted on 28/12/2026.', tgt_src='Sources: ' + SRC_V,
       steps_title='Our method, in order',
       steps=[['One line per traveller', 'Nationality, and the document that follows'],
              ['The online step', 'Done and saved before the flight'],
              ['Work on site?', 'Work papers checked separately. Entry is not work.']],
       cost_title='STILL OPEN', costs=['The decree’s number and publication', 'When the online portals open', 'We say so. We follow it.'],
       cost_src='Status read on 30/12/2026',
       gain_line='Every traveller boards with the right paper.',
       gain=['One line each', 'Online step saved', 'Work papers apart']),
  dict(tag='CONGO · MOBILITÉ · SCÉNARIO ILLUSTRATIF',
       scene=[['Lundi 4 janvier, Kinshasa.', G, 'Bold', 50], ['Votre équipe part à Brazzaville.', I, 'Black', 80],
              ['Trois passeports.', I, 'ExtraBold', 62], ['Trois papiers différents.', G, 'Black', 74]],
       scene_first=2, scene_src='Scénario illustratif · Sources : ' + SRC_V,
       passports=[['Voyageur 1', 'Sans visa + ETA', True], ['Voyageur 2', 'Sans visa + ETA', True], ['Voyageur 3', 'e-Visa', False]],
       tgt_kicker='CONGO · LOI N° 23-2026 DU 26/12/2026', tgt_big='01/01/2027',
       tgt_text='Entrée selon la nationalité : sans visa pour les Africains, avec contrôle en ligne ; e-Visa pour les autres.',
       tgt_note='Le décret e-Visa et ETA a été adopté le 28/12/2026.', tgt_src='Sources : ' + SRC_V,
       steps_title='Notre méthode, dans l’ordre',
       steps=[['Une ligne par voyageur', 'La nationalité, et le document qui en découle'],
              ['L’étape en ligne', 'Faite et enregistrée avant le vol'],
              ['Un travail sur site ?', 'Papiers de travail vérifiés à part. Entrer n’est pas travailler.']],
       cost_title='ENCORE OUVERT', costs=['Le numéro et la publication du décret', 'L’ouverture des portails en ligne', 'Nous le disons. Nous suivons.'],
       cost_src='État lu le 30/12/2026',
       gain_line='Chaque voyageur embarque avec le bon papier.',
       gain=['Une ligne chacun', 'Étape en ligne faite', 'Travail vérifié à part']),
  dest=PRV, hold=1.08)

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    w(f'example_daily_PREUVE_{D}.json', PRV)
    print('ok')
