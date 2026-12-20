"""Configs of 20/12/2026 (Videaste, Sunday run).
Investors of Mon 21/12/2026 (United States), Strategist's scripts of 20/12: A14 'Washington Accords' (myth_open) and
no. 22 'Lobito Corridor' (corridor_open). Actu of 20/12: Angola real-time e-invoicing on 01/01/2027 + DRC standardised
invoice since 15/05/2026 (ALERTE_CLOCK). Promo of 20/12: tax, standardised invoice before closing (SOLUTION_DATE).
python3 day_20-12-2026.py OUTDIR -> example_invest_21-12-2026.json, example_invest_21-12-2026_ZH.json,
example_daily_ACTU_20-12-2026.json, example_daily_ACTU_20-12-2026_ZH.json, example_daily_PROMO_20-12-2026.json
then python3 make_day20.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
WOUT = os.path.join(OUT, 'wechat')
NB = '\xa0'
def nb(s, fr):
    s = re.sub(r'(\d) (days|jours|min|M\$|%)', lambda m: m.group(1) + NB + m.group(2), s)
    if fr: s = re.sub(r' ([?:!;%»])', NB + r'\1', s).replace('« ', '«' + NB)
    return s
def fix(o, fr):
    if isinstance(o, str): return nb(o, fr)
    if isinstance(o, list): return [fix(x, fr) for x in o]
    if isinstance(o, dict): return {k: (v if k in ('out', 'music', 'model', 'bg') else fix(v, fr)) for k, v in o.items()}
    return o

# ============================== INVESTORS · 21/12/2026 · United States ==============================
DI = '21-12-2026'
TEAM_EN = [['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'On the ground', 'fbg_logo.png']]
TEAM_FR = [['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Sur le terrain', 'fbg_logo.png']]
TEAM_ZH = [['Smart Lawyer', '法律服务', 'sl_logo.png'], ['First Business Group', '实地执行', 'fbg_logo.png']]
IC = {
 'EN': dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice',
            core='We know the roadblocks before you hit them, and we clear them.', core_gold=['roadblocks', 'clear'],
            cta_pre='Talk to us before you commit:', cta_main='Book a free 15 min call', cta_alt='or DM us',
            gain_title='WHAT YOU GAIN', myth_chip='MYTH', real_chip='REALITY', of=' of ', team=TEAM_EN),
 'FR': dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique',
            core='Nous connaissons les blocages avant que vous les rencontriez, et nous les neutralisons.', core_gold=['blocages', 'neutralisons'],
            cta_pre='Parlez-nous avant de vous engager :', cta_main='Réservez un appel gratuit de 15 min', cta_alt='ou écrivez-nous',
            gain_title='CE QUE VOUS GAGNEZ', myth_chip='IDÉE REÇUE', real_chip='RÉALITÉ', of=' sur ', team=TEAM_FR),
 'ZH': dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见',
            core='我们在您遇到障碍之前就了解它们，并为您扫清障碍。', core_gold=[],
            cta_pre='在您做出承诺之前，先与我们沟通：', cta_main='预约15分钟免费通话', cta_alt='或私信我们',
            gain_title='您的收获', myth_chip='误区', real_chip='事实', of='/', team=TEAM_ZH),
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

SRC_W = 'IEA policy database · The Rio Times, 07/11/2026'
# Investors 1 · A14 · Washington Accords · opening (g) myth / reality
V(('Washington-Accords-Map', 'Accords-Washington-Carte'), 'lines',
  [['myth_open', 4.6], ['ctx_big', 4.8], ['steps_frise', 8.8], ['gain_pills', 3.8], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='DRC · CRITICAL MINERALS · US ACCESS',
       myth='The Washington Accords give you a permit in the DRC.', reality='They give preferential access. Congolese law still applies.',
       myth_src='What US companies need to know before entering the DRC',
       tgt_kicker='US–DRC STRATEGIC PARTNERSHIP AGREEMENT', tgt_big='04/12/2025',
       tgt_text='Signed: preferential access for US companies to a reserve of designated Congolese assets.',
       tgt_note='Congolese law still applies: your entity, Congolese shareholding, subcontracting.',
       tgt_src='Sources: ' + SRC_W,
       steps_title='What we check',
       steps=[['The asset: list + registry', 'On the designated list? Title registered and current at the mining registry?'],
              ['Local rules still apply', 'Local entity, Congolese shareholding (Mining Code), subcontracting reserved to majority-Congolese firms'],
              ['Every step documented', 'Each contact with officials on file: your FCPA file complete before you commit']],
       gain_line='You decide with a clear map.', gain=['What the agreement gives', 'What Congolese law requires', 'What is not yet known']),
  dict(tag='RDC · MINERAIS CRITIQUES · ACCÈS AMÉRICAIN',
       myth='Les Accords de Washington vous donnent un permis en RDC.', reality='Ils donnent un accès préférentiel. Le droit congolais s’applique toujours.',
       myth_src='Ce que les entreprises américaines doivent savoir avant d’entrer en RDC',
       tgt_kicker='PARTENARIAT STRATÉGIQUE ÉTATS-UNIS–RDC', tgt_big='04/12/2025',
       tgt_text='Signé : accès préférentiel des entreprises américaines à une réserve d’actifs congolais désignés.',
       tgt_note='Le droit congolais s’applique toujours : votre entité, la part congolaise, la sous-traitance.',
       tgt_src='Sources : AIE · The Rio Times, 07/11/2026',
       steps_title='Ce que nous vérifions',
       steps=[['L’actif : liste et cadastre', 'Sur la liste désignée ? Titre inscrit et à jour au cadastre minier ?'],
              ['Les règles locales restent', 'Entité locale, part congolaise du Code minier, sous-traitance réservée aux sociétés à capitaux majoritairement congolais'],
              ['Chaque étape documentée', 'Chaque échange avec l’administration au dossier : votre dossier FCPA complet avant l’engagement']],
       gain_line='Vous décidez sur une carte claire.', gain=['Ce que l’accord vous donne', 'Ce que le droit congolais exige', 'Ce qui reste inconnu']),
  dict(tag='刚果（金） · 关键矿产 · 美国准入',
       myth='《华盛顿协议》让您在刚果（金）直接获得许可证。', reality='它提供的是优先准入，刚果（金）法律仍然适用。',
       myth_src='美国企业进入刚果（金）之前需要了解的事项',
       tgt_kicker='美国–刚果（金）战略伙伴关系协定', tgt_big='04/12/2025',
       tgt_text='已签署：美国企业可优先获得一批指定的刚果（金）资产。',
       tgt_note='刚果（金）法律仍然适用：您的实体、刚果方持股、分包。',
       tgt_src='来源：国际能源署（IEA）政策数据库 · The Rio Times，2026年11月7日',
       steps_title='我们核查的事项',
       steps=[['资产：清单与登记', '是否在指定清单上？矿权是否已在矿业地籍处登记且有效？'],
              ['仍然适用的本地规则', '本地实体、《矿业法》规定的刚果方持股、仅限刚果资本占多数的企业承接分包'],
              ['每一步都有记录', '与政府部门的每次往来均存档：在您做出承诺之前，FCPA合规档案已完整']],
       gain_line='您依据一张清晰的地图做决定。', gain=['协议给予您的', '刚果（金）法律要求的', '尚未明确的']))

SRC_L = 'Rail Journal, 03/09/2026 · The Rio Times, 27/08/2026'
PTS = [[150, 960, 'Lobito', 'above'], [560, 900, 'Luau', 'below'], [630, 895, 'Dilolo', 'above'], [800, 830, 'Kolwezi', 'above'], [960, 1040, 'Sakania', 'left']]
# Investors 2 · no. 22 · Lobito Corridor · opening (h) corridor map
V(('Lobito-Corridor', 'Corridor-Lobito'), 'arcs',
  [['corridor_open', 5.0], ['ctx_list', 4.8], ['steps_cards', 8.4], ['gain_center', 3.8], ['core_zoom', 3.6], ['cta', 4.6]],
  dict(tag='DRC–ANGOLA · LOBITO CORRIDOR', q='Shipping through Lobito?', q_sub='One corridor, several legal regimes.',
       ocean='Atlantic', pts=PTS, border_x=595, border_lab='Border',
       sys_labels=[['Angola · not OHADA', 330], ['DRC · OHADA', 800]], map_src='Simplified diagram, not to scale',
       cost_title='What is known',
       costs=['26/08/2026: 30-year concession, Dilolo–Sakania rail (DRC)', 'Angolan section: a separate segment, another law',
              'US letter of interest: intent, not funding'],
       cost_src='Sources: ' + SRC_L + ' · DFC, 05/12/2025',
       steps_title='What we check', steps_sub='Before you commit cargo or capital',
       steps=[['Segment by segment', 'Each section under its own concession and its own law'],
              ['Who carries which risk', 'An announcement is not financing: we read who commits to what'],
              ['Contracts, border by border', 'Offtake, transport, customs under the right law, with a local correspondent in Luanda']],
       gain_line='No surprise at the border.', gain=['Who decides', 'Under which law', 'What is still open']),
  dict(tag='RDC–ANGOLA · CORRIDOR DE LOBITO', q='Vous passez par Lobito ?', q_sub='Un corridor, plusieurs régimes juridiques.',
       ocean='Atlantique', pts=PTS, border_x=595, border_lab='Frontière',
       sys_labels=[['Angola · hors OHADA', 330], ['RDC · OHADA', 800]], map_src='Schéma simplifié, pas à l’échelle',
       cost_title='Ce qui est connu',
       costs=['26/08/2026 : concession de 30 ans, rail Dilolo–Sakania (RDC)', 'Section angolaise : segment distinct, autre droit',
              'Lettre d’intérêt américaine : intention, pas financement'],
       cost_src='Sources : ' + SRC_L + ' · DFC, 05/12/2025',
       steps_title='Ce que nous vérifions', steps_sub='Avant d’engager marchandises ou capitaux',
       steps=[['Segment par segment', 'Chaque section, sa concession et son droit'],
              ['Qui porte quel risque', 'Une annonce n’est pas un financement : nous lisons qui s’engage à quoi'],
              ['Vos contrats', 'Achat, transport, douane : le bon droit à chaque frontière, avec un correspondant local à Luanda']],
       gain_line='Aucune surprise à la frontière.', gain=['Qui décide', 'Sous quel droit', 'Ce qui reste ouvert']))

# ============================== ACTU · 20/12/2026 · Angola + DRC invoices ==============================
D = '20-12-2026'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
SRC_AO = 'Mercado, 08/12/2026 · AllAfrica, 04/12/2026'
SRC_CD = 'mediacongo.net · ACP, 12/05/2026'
actu_en = dict(EN, model='ALERTE_CLOCK', hold=1.15, slow=1.0, kicker='ANGOLA · DRC · VAT INVOICES',
  headline='Angola: real-time invoices from 01/01/2027', cal_head='ANGOLA', count_from=40, count_to=12, cal_unit='days left',
  date_chip='01/01/2027', open_note='Kinshasa did it in May. Luanda does it on 1 January.',
  ctry_title='Angola, from 01/01/2027',
  ctry_rows=['Every company under the general or simplified VAT regime', 'Invoices through software validated or supplied by the AGT, the tax authority', 'Each invoice sent in real time'],
  ctry_src='Sources: ' + SRC_AO,
  twin_title='Same logic, two countries',
  twin=[['15/05/2026', 'DRC · Kinshasa', 'VAT deductible only on a standardised invoice'], ['01/01/2027', 'Angola · Luanda', 'Real-time e-invoicing, general and simplified VAT regimes']],
  twin_line='An invoice outside the tax system no longer protects you.', twin_src='Sources: mediacongo.net · ACP · Mercado · AllAfrica',
  tiles_title='Before 31/12, check in both countries',
  tiles=[['Your software', 'Validated, issuing compliant invoices'], ['Your invoice series', 'Set up in the system'],
         ['Your suppliers’ invoices', 'Valid for tax, not only for accounting?']],
  tiles_note='Smart Lawyer: Kinshasa, and Luanda with a local correspondent · First Business Group: on the ground',
  cta_pre='A group in both countries? Comment', cta_kw='INVOICE', cta_line='for a free 15 min call',
  subs=dict(open='Angola : factures en temps réel au 01/01/2027. Dans 12 jours. Kinshasa l’a fait en mai.',
            country='Toute entreprise au régime général ou simplifié de TVA ; logiciel validé ou fourni par l’AGT ; chaque facture envoyée en temps réel.',
            twin='RDC, 15/05/2026 : TVA déductible sur facture normalisée seulement. Une facture hors du système fiscal ne vous protège plus.',
            tiles='Avant le 31/12, dans les deux pays : votre logiciel, vos séries de factures, les factures de vos fournisseurs.',
            cta='Un groupe dans les deux pays ? Commentez FACTURE pour 15 minutes offertes.'),
  out=os.path.join(OUT, f'SmartLawyer_Angola-E-Invoice_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_CLOCK', hold=1.15, slow=1.0, kicker='ANGOLA · RDC · FACTURES ET TVA',
  headline='Angola : factures en temps réel au 01/01/2027', cal_head='ANGOLA', count_from=40, count_to=12, cal_unit='jours restants',
  date_chip='01/01/2027', open_note='Kinshasa l’a fait en mai. Luanda le fait le 1er janvier.',
  ctry_title='Angola, au 01/01/2027',
  ctry_rows=['Toute entreprise au régime général ou simplifié de TVA', 'Factures par un logiciel validé ou fourni par l’AGT, l’administration fiscale', 'Chaque facture envoyée en temps réel'],
  ctry_src='Sources : ' + SRC_AO,
  twin_title='Même logique, deux pays',
  twin=[['15/05/2026', 'RDC · Kinshasa', 'TVA déductible sur facture normalisée seulement'], ['01/01/2027', 'Angola · Luanda', 'Facture électronique en temps réel, régimes général et simplifié']],
  twin_line='Une facture hors du système fiscal ne vous protège plus.', twin_src='Sources : mediacongo.net · ACP · Mercado · AllAfrica',
  tiles_title='Avant le 31/12, vérifiez dans les deux pays',
  tiles=[['Votre logiciel', 'Validé, et qui émet des factures conformes'], ['Vos séries de factures', 'Paramétrées dans le système'],
         ['Factures fournisseurs', 'Valables pour le fisc, pas seulement en comptabilité ?']],
  tiles_note='Smart Lawyer : Kinshasa, et Luanda avec un correspondant local · First Business Group : terrain',
  cta_pre='Un groupe dans les deux pays ? Commentez', cta_kw='FACTURE', cta_line='pour 15 minutes offertes',
  out=os.path.join(OUT, f'SmartLawyer_Angola-Facture-Electronique_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_CLOCK', hold=1.05, slow=1.0, kicker='安哥拉 · 刚果（金） · 增值税发票',
  headline='安哥拉：自2027年1月1日起实时开具发票', cal_head='安哥拉', count_from=40, count_to=12, cal_unit='天后生效',
  date_chip='01/01/2027', open_note='金沙萨已于5月实施，罗安达将于1月1日实施。',
  ctry_title='安哥拉，自2027年1月1日起',
  ctry_rows=['适用增值税一般制度或简易制度的所有企业', '须通过安哥拉税务总局（AGT）认证或提供的软件开具发票', '每张发票实时传送'],
  ctry_src='来源：Mercado，2026年12月8日 · AllAfrica，2026年12月4日',
  twin_title='两个国家，同一逻辑',
  twin=[['15/05/2026', '刚果（金） · 金沙萨', '仅凭标准化发票方可抵扣增值税'], ['01/01/2027', '安哥拉 · 罗安达', '一般制度和简易制度：实时电子发票']],
  twin_line='游离于税务系统之外的发票，已无法再保护您。',
  twin_src='来源：mediacongo.net · ACP · Mercado · AllAfrica',
  tiles_title='12月31日之前，在两个国家核查',
  tiles=[['您的软件', '已认证，开具合规发票'], ['您的发票序列', '已在系统中设置'], ['供应商的发票', '税务上是否有效，而不仅是会计上有效？']],
  tiles_note='Smart Lawyer：金沙萨，以及与当地合作律师在罗安达 · First Business Group：实地执行',
  cta_pre='在两国都有业务？请评论', cta_kw='INVOICE', cta_line='预约15分钟免费通话',
  out=os.path.join(WOUT, f'SmartLawyer_Angola-E-Invoice_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 20/12/2026 · VAT, standardised invoice ==============================
TEAM_T_EN = 'Smart Lawyer (legal)\n+ First Business Group\n(on the ground)'
TEAM_T_FR = 'Smart Lawyer (juridique)\n+ First Business Group (terrain)'
SRC_T = 'RTNC, 03/12/2026 · Radio Okapi, 05/12/2026'
promo_en = dict(EN, model='SOLUTION_DATE', hold=1.08, slow=1.0,
  hook='Closing 2026: how many supplier invoices are worthless for VAT?', big_date='15/05/2026',
  big_label='DRC: no standardised invoice,\nno VAT deduction', big_src='Sources: ' + SRC_CD,
  inv_title='Same purchase, two invoices', inv_a=['Plain invoice', 'Deduction refused'], inv_b=['Standardised invoice', 'VAT deductible'],
  inv_line='The audit pause does not stop field checks on standardised invoices.', inv_src='Sources: ' + SRC_T,
  steps_title='Before closing: 3 steps',
  steps=[['Sort your 2026 invoices', 'Which supplier invoices are standardised'], ['Request compliant ones', 'Issued through an approved system or device'],
         ['Check your own invoicing', 'Your clients run the same test']],
  team_title=TEAM_T_EN, team=TEAM_EN,
  cta_pre='Comment', cta_kw='VAT', cta_line='Free 15 min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_VAT-Closing_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_DATE', hold=1.08, slow=1.0,
  hook='Clôture 2026 : combien de vos factures fournisseurs ne valent rien pour la TVA ?', big_date='15/05/2026',
  big_label='RDC : pas de facture normalisée,\npas de déduction de TVA', big_src='Sources : ' + SRC_CD,
  inv_title='Même achat, deux factures', inv_a=['Facture simple', 'Déduction refusée'], inv_b=['Facture normalisée', 'TVA déductible'],
  inv_line='La trêve des contrôles n’arrête pas les contrôles de terrain sur la facture normalisée.', inv_src='Sources : ' + SRC_T,
  steps_title='Avant la clôture : 3 étapes',
  steps=[['Triez vos factures 2026', 'Quelles factures fournisseurs sont normalisées'], ['Demandez des factures conformes', 'Émises par un système ou un dispositif agréé'],
         ['Vérifiez votre propre facturation', 'Vos clients font le même test']],
  team_title=TEAM_T_FR, team=TEAM_FR,
  cta_pre='Commentez', cta_kw='TVA', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_TVA-Cloture_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
