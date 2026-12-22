"""Configs of 22/12/2026 (Videaste, Tuesday run).
Investors of Wed 23/12/2026 (France, Netherlands, Italy), Strategist's scripts of 22/12:
  A16 'Bidding for Congo oil work? We check local content before price' (split_open, opening (f))
  no. 47 'Brazzaville opens to Africans on 1 January. European staff still need an e-visa' (dl_open, opening (e)).
Actu of 22/12: end of cash payments in foreign currency in the DRC on 09/04/2027 (ALERTE_BIG, opening (b)).
Promo of 22/12: BCC licence for payment services (SOLUTION_LAW, opening (c)).
python3 day_22-12-2026.py OUTDIR -> example_invest_23-12-2026.json, example_invest_23-12-2026_ZH.json,
example_daily_ACTU_22-12-2026.json, example_daily_ACTU_22-12-2026_ZH.json, example_daily_PROMO_22-12-2026.json
then python3 make_day22.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
WOUT = os.path.join(OUT, 'wechat')
NB = '\xa0'
def nb(s, fr):
    s = re.sub(r'(\d) (days|jours|min|M\$|%|years|ans|catégories|categories)', lambda m: m.group(1) + NB + m.group(2), s)
    if fr: s = re.sub(r' ([?:!;%»])', NB + r'\1', s).replace('« ', '«' + NB)
    return s
def fix(o, fr):
    if isinstance(o, str): return nb(o, fr)
    if isinstance(o, list): return [fix(x, fr) for x in o]
    if isinstance(o, dict): return {k: (v if k in ('out', 'music', 'model', 'bg') else fix(v, fr)) for k, v in o.items()}
    return o

# ============================== INVESTORS · 23/12/2026 · France, Netherlands, Italy ==============================
DI = '23-12-2026'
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
def V(subj, bg, scenes, en, fr, zh=None, hold=1.15):
    for lang, d, sj in (('EN', en, subj[0]), ('FR', fr, subj[1])):
        c = dict(IC[lang]); c.update(d); c.update(bg=bg, scenes=scenes, hold=hold, slow=1.08)
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{sj}_{lang}_{DI}_hugo.mp4')
        INV.append(fix(c, lang == 'FR'))
    if zh:
        c = dict(IC['ZH']); c.update(zh); c.update(bg=bg, scenes=scenes, hold=0.97, slow=1.0)
        c['out'] = os.path.join(WOUT, f'SmartLawyer_INVEST_{subj[0]}_ZH_{DI}_hugo.mp4')
        INV_ZH.append(c)

SRC_H = 'UNCTAD, 05/2017 · French Treasury, 29/04/2021'
SRC_H_FR = 'CNUCED, 05/2017 · DG Trésor, 29/04/2021'
# Investors 1 · A16 · Congo oil local content · opening (f) before / after split screen
V(('Congo-Oil-Local-Content', 'Congo-Petrole-Contenu-Local'), 'tri',
  [['split_open', 4.4], ['ctx_big', 4.6], ['step1', 2.9], ['step2', 2.9], ['step3', 3.1], ['gain_center', 3.6], ['core_zoom', 3.6], ['cta', 4.6]],
  dict(tag='CONGO-BRAZZAVILLE · OIL · LOCAL CONTENT',
       top_chip='THE USUAL REFLEX', top='The lowest price wins the bid.', top_note='That is where most bid teams start.',
       bot_chip='CONGO’S HYDROCARBONS CODE', bot='Local content comes first.', bot_note='Bidding for oil work? Start there, not with price.',
       tgt_kicker='LAW 28-2016 · 12 OCTOBER 2016', tgt_big='+10%',
       tgt_text='Priority to Congolese suppliers, even when their offer costs up to 10% more',
       tgt_note='Congolese staff get priority too.', tgt_src='Sources: ' + SRC_H,
       steps_title='HOW WE WORK',
       steps=[['Who carries which obligation', 'Operator, contractor, subcontractor or supplier'],
              ['A local content plan you can document', 'Congolese hires and training, local suppliers, national partners'],
              ['Texts re-read before each bid', 'Implementing texts in force, checked with the ministry: what is settled, what is not']],
       gain_line='A bid built to pass the local content review.', gain=['Obligations mapped', 'A plan you can show', 'No surprise after award']),
  dict(tag='CONGO-BRAZZAVILLE · PÉTROLE · CONTENU LOCAL',
       top_chip='LE RÉFLEXE HABITUEL', top='L’offre la moins chère l’emporte.', top_note='C’est là que commencent la plupart des équipes d’offre.',
       bot_chip='CODE DES HYDROCARBURES DU CONGO', bot='Le contenu local passe d’abord.', bot_note='Un marché pétrolier en vue ? Commencez par là, pas par le prix.',
       tgt_kicker='LOI 28-2016 · 12 OCTOBRE 2016', tgt_big='+10 %',
       tgt_text='Priorité aux fournisseurs congolais, même quand leur offre coûte jusqu’à 10 % de plus',
       tgt_note='Le personnel congolais est aussi prioritaire.', tgt_src='Sources : ' + SRC_H_FR,
       steps_title='NOTRE MÉTHODE',
       steps=[['Qui porte quelle obligation', 'Opérateur, contractant, sous-traitant ou fournisseur'],
              ['Un plan de contenu local documenté', 'Recrutement et formation de Congolais, fournisseurs locaux, partenaires nationaux'],
              ['Les textes relus avant chaque offre', 'Textes d’application en vigueur, vérifiés auprès du ministère : ce qui est acquis, ce qui ne l’est pas']],
       gain_line='Une offre construite pour passer l’examen du contenu local.', gain=['Obligations identifiées', 'Un plan à montrer', 'Aucune surprise ensuite']),
  dict(tag='刚果（布） · 石油 · 本地成分',
       top_chip='常见做法', top='最低价中标。', top_note='多数投标团队都从价格开始。',
       bot_chip='刚果（布）《碳氢化合物法》', bot='本地成分优先。', bot_note='想承接石油项目？先看本地成分，而不是价格。',
       tgt_kicker='2016年10月12日第28-2016号法律', tgt_big='+10%',
       tgt_text='刚果本地供应商享有优先权，即使其报价高出最多10%',
       tgt_note='刚果籍员工同样享有优先。', tgt_src='来源：联合国贸发会议，2017年5月 · 法国财政部，2021年4月29日',
       steps_title='我们的方法',
       steps=[['谁承担哪项义务', '作业者、承包商、分包商还是供应商'],
              ['可以举证的本地成分计划', '刚果员工招聘与培训、本地供应商、本国合作伙伴'],
              ['每次投标前重读法规', '向主管部委核实现行实施文本：哪些已确定，哪些尚未确定']],
       gain_line='投标经得起本地成分审查。', gain=['义务一目了然', '计划有据可查', '中标后无意外']))

SRC_V = 'ATTA, 10/12/2026 · VisasNews, 09/12/2026'
# Investors 2 · no. 47 · Congo e-visa for European teams · opening (e) deadline
V(('Congo-January-Entry-Rules', 'Congo-Regles-Entree-Janvier'), 'lines',
  [['dl_open', 4.8], ['ctx_cards', 4.8], ['steps_frise', 8.6], ['gain_icons', 3.6], ['core_lines', 3.4], ['cta', 4.6]],
  dict(tag='CONGO-BRAZZAVILLE · BUSINESS TRAVEL',
       dl_kicker='NEW ENTRY RULES · CONGO-BRAZZAVILLE', dl_big='01/01', dl_size=280, dl_unit='2027',
       dl_text='Sending a team to Congo in January? Check one thing first.',
       tl_start='Today', tl_end='01/01/2027', today_frac=1.0, tl_today='Day 1', dl_src='Sources: ' + SRC_V,
       cost_title='WHAT IS ANNOUNCED',
       costs=['Africans: no visa, but an e-travel authorisation (ETA)', 'Other travellers: e-visa, 8 categories', 'Forms online. No launch date announced.'],
       cost_src='Sources: ' + SRC_V,
       steps_title='What we check',
       steps=[['One document per traveller', 'Each nationality checked: a mixed team may need both an ETA and an e-visa'],
              ['The right category for the mission', 'Business or employment: the e-visa has eight categories'],
              ['The portal, followed', 'Travel booked once a file is actually filed']],
       gain_line='No surprise at boarding.', gain=['Right document', 'Right category', 'File status known']),
  dict(tag='CONGO-BRAZZAVILLE · DÉPLACEMENTS D’AFFAIRES',
       dl_kicker='NOUVELLES RÈGLES D’ENTRÉE · CONGO-BRAZZAVILLE', dl_big='01/01', dl_size=280, dl_unit='2027',
       dl_text='Une équipe au Congo en janvier ? Vérifiez d’abord une chose.',
       tl_start='Aujourd’hui', tl_end='01/01/2027', today_frac=1.0, tl_today='Jour J', dl_src='Sources : ' + SRC_V,
       cost_title='CE QUI EST ANNONCÉ',
       costs=['Africains : sans visa, mais avec une autorisation (ETA)', 'Autres voyageurs : e-visa, 8 catégories', 'Formulaires en ligne. Aucune date d’ouverture annoncée.'],
       cost_src='Sources : ' + SRC_V,
       steps_title='Ce que nous vérifions',
       steps=[['Un document par voyageur', 'La nationalité de chacun : une équipe mixte peut avoir besoin d’une ETA et d’un e-visa'],
              ['La bonne catégorie pour la mission', 'Affaires ou emploi : l’e-visa compte huit catégories'],
              ['Le portail, suivi', 'Les voyages calés une fois le dossier réellement déposé']],
       gain_line='Aucune surprise à l’embarquement.', gain=['Le bon document', 'La bonne catégorie', 'Dossier suivi']))

# ============================== ACTU · 22/12/2026 · end of cash FX payments in the DRC ==============================
D = '22-12-2026'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
SRC_A = 'actualite.cd, 29/11/2026 · Capmad, 16/11/2026'
actu_en = dict(EN, model='ALERTE_BIG', hold=1.1, slow=1.0, kicker='DRC · BANKING · CENTRAL BANK OF CONGO',
  big='09/04', big_size=220, big_label='2027', head1='From 9 April 2027, cash dollars won’t pay for your purchases.', head2='Is your payroll ready?',
  dec_kicker='BCC · MONETARY POLICY COMMITTEE', dec_date='09/04/2027',
  dec_what='No more cash payments in foreign currency for goods and services.',
  dec_note='Importing foreign banknotes: reserved to the BCC.', src='Sources: ' + SRC_A,
  rule_kicker='WHAT STAYS ALLOWED', rule_words=['Cash in francs', 'Dollars by transfer, card, mobile money', 'Dollar accounts'],
  rule_note='Only cash payments in foreign currency end.',
  clock_title='The BCC implementing text', clock_mid='NOT PUBLISHED', clock_start='Date unknown', clock_end='09/04/2027',
  clock_note='Thresholds and penalties: not published yet.',
  checks_title='What we check, in order',
  checks=[['Every cash-dollar payment', 'Payroll, rent, suppliers, field cash'],
          ['Payment method in contracts', 'Transfer, card or mobile money, in writing'],
          ['The BCC text', 'Followed until thresholds and penalties are out']],
  cta_pre='Comment', cta_kw='CASH', cta_line='for a free 15-min call',
  subs={'open': 'Dès le 9 avril 2027, le dollar cash ne paiera plus vos achats. Votre paie est-elle prête ?',
        'decision': 'Plus de paiement en espèces en devises pour les biens et services. Importation de billets : réservée à la BCC.',
        'rule': 'Reste permis : le cash en francs, les dollars par virement, carte, mobile money, et vos comptes en dollars.',
        'clock': 'Le texte d’application de la BCC : seuils et sanctions pas encore publiés.',
        'checks': 'Dans l’ordre : chaque paiement en dollars cash, le moyen de paiement dans les contrats, le texte de la BCC.',
        'cta': 'Commentez CASH pour 15 minutes offertes.'},
  out=os.path.join(OUT, f'SmartLawyer_Cash-Dollars-End_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_BIG', hold=1.1, slow=1.0, kicker='RDC · BANQUE · BANQUE CENTRALE DU CONGO',
  big='09/04', big_size=220, big_label='2027', head1='Dès le 9 avril 2027, le dollar cash ne paiera plus vos achats.', head2='Votre paie est-elle prête ?',
  dec_kicker='BCC · COMITÉ DE POLITIQUE MONÉTAIRE', dec_date='09/04/2027',
  dec_what='Plus de paiement en espèces en devises pour les biens et services.',
  dec_note='Importation de billets étrangers : réservée à la BCC.', src='Sources : ' + SRC_A,
  rule_kicker='CE QUI RESTE PERMIS', rule_words=['Cash en francs', 'Dollars par virement, carte, mobile money', 'Comptes en USD'],
  rule_note='Seul le paiement en espèces en devises s’arrête.',
  clock_title='Le texte d’application de la BCC', clock_mid='PAS PUBLIÉ', clock_start='Date inconnue', clock_end='09/04/2027',
  clock_note='Seuils et sanctions : pas encore publiés.',
  checks_title='Ce que nous vérifions, dans l’ordre',
  checks=[['Chaque paiement en dollars cash', 'Paie, loyers, fournisseurs, caisse terrain'],
          ['Le paiement au contrat', 'Virement, carte ou mobile money, par écrit'],
          ['Le texte de la BCC', 'Suivi jusqu’à la publication des seuils et sanctions']],
  cta_pre='Commentez', cta_kw='CASH', cta_line='pour un appel gratuit de 15 min',
  out=os.path.join(OUT, f'SmartLawyer_Fin-Cash-Devises_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_BIG', hold=1.05, slow=1.0, kicker='刚果（金） · 银行 · 刚果中央银行',
  big='09/04', big_size=220, big_label='2027', head1='自2027年4月9日起，美元现金将不能再用于购物付款。', head2='您的工资发放准备好了吗？',
  dec_kicker='刚果中央银行 · 货币政策委员会', dec_date='09/04/2027',
  dec_what='商品和服务不再用外币现金支付。',
  dec_note='外币钞票进口：仅限刚果中央银行。', src='来源：actualite.cd，2026年11月29日 · Capmad，2026年11月16日',
  rule_kicker='仍然允许', rule_words=['刚果法郎现金', '美元转账、刷卡、移动支付', '美元账户'],
  rule_note='只有外币现金支付被取消。',
  clock_title='刚果中央银行实施文本', clock_mid='尚未公布', clock_start='日期未知', clock_end='09/04/2027',
  clock_note='门槛和处罚：尚未公布。',
  checks_title='我们按顺序核查',
  checks=[['每一笔美元现金支付', '工资、房租、供应商、现场现金'],
          ['合同中的支付方式', '转账、刷卡或移动支付，写入合同'],
          ['刚果中央银行文本', '持续跟进，直至门槛和处罚公布']],
  cta_pre='请评论', cta_kw='CASH', cta_line='预约15分钟免费通话',
  out=os.path.join(WOUT, f'SmartLawyer_Cash-Dollars-End_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 22/12/2026 · BCC licence for payment services ==============================
promo_en = dict(EN, model='SOLUTION_LAW', hold=1.08, slow=1.0,
  pain='April 2027: your clients pay cashless. Is your payment app licensed?',
  doc_head='DRC · BCC · SUMMARY',
  doc_lines=[['From 09/04/2027:', True], ['no cash FX payments for goods and services.', False],
             ['Still allowed:', True], ['transfer, card, terminal, mobile money.', False]],
  wrong='The right licence?', src='Sources: ' + SRC_A,
  cmp_title='Where dollar payments go', cmp=[['Cash dollars', 'Ends on 09/04/2027'], ['Card · mobile money', 'Stays allowed']],
  cmp_note='Your activity decides your BCC category.',
  steps_title='Three steps, in order', tab='STEP',
  steps=[['Your exact activity', 'What your solution really does with money, in writing'],
         ['The right BCC category', 'Matched to that activity before anything is filed'],
         ['A complete file', 'Built in full and followed with the Central Bank']],
  team_title='Smart Lawyer (legal) + First Business Group (on the ground)', team=TEAM_EN,
  cta_pre='Comment', cta_kw='BCC', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Payment-Licence-2027_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_LAW', hold=1.08, slow=1.0,
  pain='Avril 2027 : vos clients paieront sans cash. Votre solution est-elle agréée ?',
  doc_head='RDC · BCC · RÉSUMÉ',
  doc_lines=[['Dès le 09/04/2027 :', True], ['plus de paiement en espèces en devises (biens, services).', False],
             ['Reste permis :', True], ['virement, carte, terminal, mobile money.', False]],
  wrong='Le bon agrément ?', src='Sources : ' + SRC_A,
  cmp_title='Où vont les paiements en dollars', cmp=[['Dollars cash', 'Fin le 09/04/2027'], ['Carte · mobile money', 'Reste permis']],
  cmp_note='Votre activité décide de votre catégorie BCC.',
  steps_title='Trois étapes, dans l’ordre', tab='ÉTAPE',
  steps=[['Votre activité exacte', 'Ce que votre solution fait réellement avec l’argent, par écrit'],
         ['La bonne catégorie BCC', 'Rattachée à cette activité avant tout dépôt'],
         ['Un dossier complet', 'Monté en entier et suivi auprès de la Banque centrale']],
  team_title='Smart Lawyer (juridique) + First Business Group (sur le terrain)', team=TEAM_FR,
  cta_pre='Commentez', cta_kw='BCC', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Agrement-Paiement-2027_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
