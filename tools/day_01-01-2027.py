"""Configs of 01/01/2027 (Videaste, Friday run).
Investors of Sat 02/01/2027 (CHINA), Strategist scripts of 01/01:
  A26 "Is your DRC subcontractor really Congolese-owned? The check we run first" (myth_open, opening (g) myth / reality).
  no. 67 "DRC cobalt: your 2027 quota is not a right yet" (cobalt_map_open, opening (h) map / route).
Actu of 01/01: AGOA ends for Rwanda and South Africa, the DRC stays eligible to 12/2028 (ALERTE_SPLIT2, opening (f)), keyword EXPORT.
Promo of 01/01: outsourced lawyer for SMEs, three 2027 dates (SOLUTION_CAL, opening (e) deadline), keyword START.
python3 day_01-01-2027.py OUTDIR, then python3 make_day0101.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
WOUT = os.path.join(OUT, 'wechat')
NB = '\xa0'
def nb(s, fr):
    s = re.sub(r'(\d) (days|jours|min|M\$|Md|M|bn|FCFA|%|years|ans|milliard|billion|millions)', lambda m: m.group(1) + NB + m.group(2), s)
    s = re.sub(r'(n°|No\.|art\.) (\d)', lambda m: m.group(1) + NB + m.group(2), s)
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
            gain_title='WHAT YOU GAIN', of=' of ', team=TEAM_EN),
 'FR': dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique',
            core='Nous connaissons les blocages avant que vous les rencontriez, et nous les neutralisons.', core_gold=['blocages', 'neutralisons'],
            cta_pre='Parlez-nous avant de vous engager :', cta_main='Réservez un appel gratuit de 15 min', cta_alt='ou écrivez-nous',
            gain_title='CE QUE VOUS GAGNEZ', of=' sur ', team=TEAM_FR),
 'ZH': dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见',
            core='障碍未到，我们先知；\n障碍出现，我们清除。', core_gold=[],
            cta_pre='在您做出承诺之前，先与我们沟通：', cta_main='预约15分钟免费通话', cta_alt='或私信我们',
            gain_title='您的收获', of='/', team=TEAM_ZH),
}
INV, INV_ZH = [], []
def V(subj, date, kind, bg, scenes, en, fr, zh=None, hold=1.12):
    for lang, d, sj in (('EN', en, subj[0]), ('FR', fr, subj[1])):
        c = dict(IC[lang]); c.update(d); c.update(bg=bg, scenes=scenes, hold=hold, slow=1.08)
        c['out'] = os.path.join(OUT, f'SmartLawyer_{kind}_{sj}_{lang}_{date}_hugo.mp4')
        INV.append(fix(c, lang == 'FR'))
    if zh:
        c = dict(IC['ZH']); c.update(zh); c.update(bg=bg, scenes=scenes, hold=0.92, slow=1.0)
        c['out'] = os.path.join(WOUT, f'SmartLawyer_{kind}_{subj[0]}_ZH_{date}_hugo.mp4')
        INV_ZH.append(c)

for _l, (m, r) in {'EN': ('MYTH', 'REALITY'), 'FR': ('IDÉE REÇUE', 'RÉALITÉ'), 'ZH': ('误区', '事实')}.items():
    IC[_l].update(myth_chip=m, real_chip=r)

# ============================== INVESTORS · 02/01/2027 · CHINA ==============================
DI = '02-01-2027'
SRC_S = 'Miningmx, 18/12/2026 · SMM, 22/12/2026'
# Investors 1 · A26 · subcontractor ownership check · opening (g) myth / reality
V(('Subcontractor-Ownership-Check', 'Sous-Traitant-Capitaux-Congolais'), DI, 'INVEST', 'arcs',
  [['myth_open', 5.0], ['ctx_big', 4.6], ['steps_frise', 8.6], ['gain_center', 3.6], ['core_zoom', 3.4], ['cta', 4.6]],
  dict(tag='DRC · MINING · SUBCONTRACTING',
       myth='“Registered in Kinshasa, so it is Congolese-owned.”',
       reality='Eligibility depends on who really owns it and who manages it.',
       myth_src='Sources: ' + SRC_S,
       tgt_kicker='ARSP · THE SUBCONTRACTING REGULATOR · 16/12/2026', tgt_big='51%',
       tgt_text='A whole open-pit mining tender cancelled over suspected front companies.',
       tgt_note='An eligible subcontractor is at least 51% Congolese-owned.', tgt_src='Sources: ' + SRC_S,
       steps_title='What we check before you sign',
       steps=[['Shareholders, RCCM extract', 'The register: at least 51% Congolese'],
              ['Who manages, who signs', 'The real managers and signatories, not just the owners'],
              ['ARSP file before the bid', 'The partner’s ARSP documents in your file']],
       gain_line='Your bid already answers the regulator’s first question.',
       gain=['Partner verified', 'File complete', 'No surprises']),
  dict(tag='RDC · MINES · SOUS-TRAITANCE',
       myth='« Immatriculé à Kinshasa, donc à capitaux congolais. »',
       reality='L’éligibilité dépend de qui détient réellement la société et de qui la dirige.',
       myth_src='Sources : ' + SRC_S,
       tgt_kicker='ARSP · LE RÉGULATEUR DE LA SOUS-TRAITANCE · 16/12/2026', tgt_big='51 %',
       tgt_text='Tout un appel d’offres minier à ciel ouvert annulé sur soupçon de sociétés écrans.',
       tgt_note='Un sous-traitant éligible est détenu à 51 % au moins par des Congolais.', tgt_src='Sources : ' + SRC_S,
       steps_title='Ce que nous vérifions avant votre signature',
       steps=[['Actionnaires, extrait RCCM', 'Le registre : 51 % congolais au moins'],
              ['Qui dirige, qui signe', 'Les vrais dirigeants et signataires, pas seulement les détenteurs'],
              ['Dossier ARSP avant l’offre', 'Les documents ARSP du partenaire dans votre dossier']],
       gain_line='Votre offre répond déjà à la première question du régulateur.',
       gain=['Partenaire vérifié', 'Dossier complet', 'Aucune surprise']),
  dict(tag='刚果（金） · 采矿 · 分包',
       myth='“在金沙萨注册，就是刚果人持股。”',
       reality='是否合格，取决于公司实际由谁持有、由谁管理。',
       myth_src='来源：Miningmx，2026年12月18日 · SMM，2026年12月22日',
       tgt_kicker='分包监管机构ARSP · 16/12/2026', tgt_big='51%',
       tgt_text='以涉嫌空壳公司为由，一整项露天矿招标被取消。',
       tgt_note='合格分包商须至少51%由刚果人持股。', tgt_src='来源：Miningmx，2026年12月18日 · SMM，2026年12月22日',
       steps_title='签约前我们核查什么',
       steps=[['股东名册与RCCM摘录', '刚果人至少持股51%'],
              ['谁管理、谁签字', '实际管理人和签字人，而不仅是持股人'],
              ['投标前的ARSP档案', '合作方的ARSP文件归入您的档案']],
       gain_line='您的投标已经回答了监管机构的第一个问题。',
       gain=['合作方已核实', '档案完整', '没有意外']), hold=1.12)

# Investors 2 · no. 67 · cobalt 2027 quotas are not rights yet · opening (h) map / route
SRC_C = 'Agence Ecofin, 23/11/2026 · Bankable, 24/11/2026'
V(('Cobalt-2027-Quota', 'Cobalt-Quota-2027'), DI, 'INVEST', 'lines',
  [['cobalt_map_open', 5.2], ['ctx_card', 5.0], ['steps_outline', 8.6], ['gain_pills', 3.8], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='DRC · COBALT · EXPORTS', pins=['LUALABA', 'SHANGHAI'], halt='HALTED SINCE 30/11/2026',
       q='Buying DRC cobalt for 2027?', q_sub='Is the quota really secured?',
       date='30/11/2026', date_what='DRC cobalt exports halted',
       ctx1='All exports, artisanal included, until a new decision expressly allows them.',
       ctx2='Unshipped volumes do not roll over automatically. 2026 and 2027 rights guarantee nothing at restart.',
       ctx_src='Sources: ' + SRC_C,
       steps_title='How we work',
       steps=[['Allocated vs shipped', 'Rebuilt month by month'],
              ['Contracts on authorised volumes', 'Each supply contract aligned'],
              ['The new decision, word for word', 'Volumes and allocation rules, read before shipping resumes']],
       gain_line='A first review is planned four months after the halt. Your plan does not rest on a guess.',
       gain=['Volumes rebuilt', 'Contracts aligned', 'Decision read']),
  dict(tag='RDC · COBALT · EXPORTATIONS', pins=['LUALABA', 'SHANGHAI'], halt='ARRÊT DEPUIS LE 30/11/2026',
       q='Vous achetez du cobalt de RDC pour 2027 ?', q_sub='Le quota est-il vraiment acquis ?',
       date='30/11/2026', date_what='Exportations de cobalt de la RDC arrêtées',
       ctx1='Toutes les exportations, artisanal compris, jusqu’à une décision expresse de reprise.',
       ctx2='Volumes non expédiés : pas de report automatique. Droits 2026 et 2027 : aucune garantie à la reprise.',
       ctx_src='Sources : ' + SRC_C,
       steps_title='Notre méthode',
       steps=[['Attribué et expédié', 'Reconstitués mois par mois'],
              ['Contrats sur les volumes autorisés', 'Chaque contrat aligné'],
              ['La nouvelle décision, mot à mot', 'Volumes et règles d’attribution lus avant la reprise des envois']],
       gain_line='Un premier réexamen est prévu quatre mois après l’arrêt. Votre plan ne repose pas sur une supposition.',
       gain=['Volumes reconstitués', 'Contrats alignés', 'Décision lue']), hold=1.12)

# ============================== ACTU · 01/01/2027 · AGOA ==============================
D = '01-01-2027'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
SRC_G = 'USTR, 02/11/2026 · GHY International, 03/11/2026 · Radio Okapi, 25/09/2026 · CRS, 16/11/2026'
actu_en = dict(EN, model='ALERTE_SPLIT2', hold=1.12, slow=1.0, kicker='DRC · EXPORTS TO THE US · AGOA',
  top_chip='RWANDA · SOUTH AFRICA', top='Out of AGOA since 01/01/2027.', top_note='US duty-free access under AGOA ends for both countries.',
  bot_chip='DRC', bot='Still eligible.', bot_note='AGOA now runs to December 2028.',
  fx_kicker='FROM 01/01/2027', fx_title='What is confirmed',
  facts=['Rwanda and South Africa: AGOA benefits end', 'The DRC keeps its eligibility', 'AGOA extended to December 2028'],
  fx_src='Sources: ' + SRC_G,
  dc_title='Three checks before you ship', docs=['Your product line: covered?', 'Origin: prove where it was made', 'ANAPEX: procedures and standards'],
  cta_pre='What would you sell in the US? Comment', cta_kw='EXPORT', cta_line='for a free 15-min call',
  subs=dict(open='Le Rwanda et l’Afrique du Sud sortent de l’AGOA au 01/01/2027. La RDC reste éligible, jusqu’en décembre 2028.',
            facts='Fin de l’AGOA pour le Rwanda et l’Afrique du Sud ; la RDC reste éligible ; l’AGOA court jusqu’en décembre 2028.',
            docs='Votre produit est-il couvert ? Prouvez l’origine. Passez par l’ANAPEX pour les procédures et les normes.',
            cta='Commentez EXPORT pour un appel gratuit de 15 minutes.'),
  out=os.path.join(OUT, f'SmartLawyer_AGOA-DRC-Still-In_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_SPLIT2', hold=1.12, slow=1.0, kicker='RDC · EXPORT VERS LES USA · AGOA',
  top_chip='RWANDA · AFRIQUE DU SUD', top='Hors de l’AGOA depuis le 01/01/2027.', top_note='Fin de l’accès sans droits au marché américain au titre de l’AGOA.',
  bot_chip='RDC', bot='Toujours éligible.', bot_note='L’AGOA court désormais jusqu’en décembre 2028.',
  fx_kicker='DEPUIS LE 01/01/2027', fx_title='Ce qui est confirmé',
  facts=['Rwanda et Afrique du Sud : fin des avantages AGOA', 'La RDC conserve son éligibilité', 'AGOA prolongé jusqu’en décembre 2028'],
  fx_src='Sources : ' + SRC_G,
  dc_title='Trois vérifications avant d’expédier', docs=['Votre ligne de produit : couverte ?', 'L’origine : prouvez où il est fabriqué', 'ANAPEX : procédures et normes'],
  cta_pre='Que vendriez-vous aux USA ? Commentez', cta_kw='EXPORT', cta_line='pour 15 minutes offertes',
  out=os.path.join(OUT, f'SmartLawyer_AGOA-RDC-Reste-Eligible_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_SPLIT2', hold=0.95, slow=1.0, kicker='刚果（金） · 对美出口 · AGOA',
  top_chip='卢旺达 · 南非', top='自01/01/2027起退出AGOA。', top_note='两国在AGOA下对美免关税准入终止。',
  bot_chip='刚果（金）', bot='仍然符合资格。', bot_note='AGOA现延长至2028年12月。',
  fx_kicker='自01/01/2027起', fx_title='已确认的信息',
  facts=['卢旺达和南非：AGOA优惠终止', '刚果（金）保留资格', 'AGOA延长至2028年12月'],
  fx_src='来源：USTR，2026年11月2日 · GHY，2026年11月3日 · Radio Okapi，2026年9月25日 · CRS，2026年11月16日',
  dc_title='发货前的三项核查', docs=['您的产品是否在覆盖范围内？', '原产地：证明产品在哪里制造', 'ANAPEX：程序与标准'],
  cta_pre='您想向美国出售什么？请评论', cta_kw='EXPORT', cta_line='预约15分钟免费通话',
  out=os.path.join(WOUT, f'SmartLawyer_AGOA-DRC-Still-In_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 01/01/2027 · outsourced lawyer for SMEs ==============================
promo_en = dict(EN, model='SOLUTION_CAL', hold=1.0, slow=1.0,
  top='2027 · THREE DATES', count='23/01', count_label='END OF THE AUDIT TRUCE',
  pain1='Three 2027 dates can cost your business.', pain2='Who is tracking them?',
  rule_kicker='OUTSOURCED LAWYER · SMEs', rule_big='One calendar',
  rule_text='Each date tied to its text, read before the deadline.',
  src='Sources: RTNC, 03/12/2026 · Actualite.cd, 06/12/2026 · RTNC, 08/12/2026 · LePoint.cd, 07/10/2026 · Mediacongo, 10/04/2026 · Capmad, 16/11/2026',
  steps_title='Three dates in 2027', tab='DATE',
  steps=[['23/01 · audit truce', 'The truce ends. Taxes were due all along'],
         ['AMO · 2% + 0.5%', 'Employer and employee. Start date to confirm'],
         ['09/04 · cash payments', 'No more cash in foreign currency. Transfer, card, mobile money still allowed']],
  stamp='ONE CALENDAR,\nONE OWNER', stamp_note='What is not yet official, we mark as open.',
  team_title='Smart Lawyer (legal)\n+ First Business Group\n(on the ground)', team=TEAM_EN,
  cta_pre='Comment', cta_kw='START', cta_line='Free 15-min consultation', cta_price='Price on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_SME-Outsourced-Lawyer_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_CAL', hold=1.0, slow=1.0,
  top='2027 · TROIS DATES', count='23/01', count_label='FIN DE LA TRÊVE DES CONTRÔLES',
  pain1='Trois dates de 2027 peuvent coûter cher à votre entreprise.', pain2='Qui les suit ?',
  rule_kicker='JURISTE EXTERNALISÉ · PME', rule_big='Un seul calendrier',
  rule_text='Chaque date reliée à son texte, lu avant l’échéance.',
  src='Sources : RTNC, 03/12/2026 · Actualite.cd, 06/12/2026 · RTNC, 08/12/2026 · LePoint.cd, 07/10/2026 · Mediacongo, 10/04/2026 · Capmad, 16/11/2026',
  steps_title='Trois dates en 2027', tab='DATE',
  steps=[['23/01 · contrôles', 'Fin de la trêve des contrôles. Les impôts sont restés dus'],
         ['AMO · 2 % + 0,5 %', 'Employeur et salarié. Date de départ à confirmer'],
         ['09/04 · espèces', 'Fin des paiements en espèces en devises. Virement, carte, mobile money permis']],
  stamp='UN CALENDRIER,\nUN RESPONSABLE', stamp_note='Ce qui n’est pas encore officiel, nous le marquons comme ouvert.',
  team_title='Smart Lawyer (juridique)\n+ First Business Group\n(sur le terrain)', team=TEAM_FR,
  cta_pre='Commentez', cta_kw='START', cta_line='Consultation gratuite de 15 min', cta_price='Prix sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_PME-Juriste-Externalise_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
