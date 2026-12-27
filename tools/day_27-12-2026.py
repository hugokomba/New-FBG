"""Configs of 27/12/2026 (Videaste, Sunday run).
Investors of Mon 28/12/2026 (UNITED STATES), Strategist scripts of 27/12:
  A21 "Who really owns your partner? The ownership check we run before you sign" (q_open, opening (a) direct question)
  no. 55 "A front company sank the whole tender" (law_open, opening (c) highlighted rule summary).
Actu of 27/12: Angola beneficial-ownership law No. 7/26, 15/02/2027 (ALERTE_CLOCK, opening (e) countdown), keyword ANGOLA.
Promo of 27/12: ARSP and local content, three proofs before a mining bid (SOLUTION_BID, opening (d) concrete scene), keyword ARSP.
python3 day_27-12-2026.py OUTDIR, then python3 make_day27.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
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




# ============================== INVESTORS · 28/12/2026 · UNITED STATES ==============================
DI = '28-12-2026'
SRC_B = 'CMS, 31/08/2026 · PwC Portugal, 02/10/2026'
# Investors 1 · A21 · who owns your partner · opening (a) direct question
V(('Who-Owns-Your-Partner', 'Qui-Possede-Votre-Partenaire'), DI, 'INVEST', 'arcs',
  [['q_open', 4.4], ['ctx_card', 5.6], ['steps_cards', 8.6], ['gain_icons', 3.8], ['core_lines', 3.6], ['cta', 4.6]],
  dict(tag='DRC–ANGOLA · OUR APPROACH · DUE DILIGENCE',
       q='Before you sign in the DRC: who really owns your partner?', q_sub='Every name behind it, on paper, before you sign.',
       date='15/02/2027', date_what='Angola: deadline to register real owners',
       ctx1='Every company operating in Angola, foreign branches included, must name its real owners on a central register.',
       ctx2='Still open: the register’s own rules.', ctx_src='Sources: ' + SRC_B,
       steps_title='How we work', steps_sub='Before you sign',
       steps=[['The ownership chain', 'Traced up to the people at the top'],
              ['Each country’s registers', 'Trade registers in the DRC and Congo; Angola with our local correspondent'],
              ['One dated file', 'What is confirmed, and what is still open']],
       gain_line='Your compliance team decides on documents, not on assurances.',
       gain=['Every name known', 'Registers compared', 'Open points dated']),
  dict(tag='RDC–ANGOLA · NOTRE APPROCHE · DILIGENCE',
       q='Avant de signer en RDC : qui possède vraiment votre partenaire ?', q_sub='Chaque nom derrière lui, par écrit, avant de signer.',
       date='15/02/2027', date_what='Angola : date limite pour déclarer les vrais propriétaires',
       ctx1='Chaque société qui opère en Angola, succursales étrangères comprises, doit inscrire ses vrais propriétaires à un registre central.',
       ctx2='Encore ouvert : les règles du registre.', ctx_src='Sources : ' + SRC_B,
       steps_title='Notre méthode', steps_sub='Avant votre signature',
       steps=[['La chaîne de détention', 'Remontée jusqu’aux personnes physiques au sommet'],
              ['Les registres de chaque pays', 'RCCM en RDC et au Congo ; Angola avec notre correspondant local'],
              ['Un dossier daté', 'Ce qui est confirmé, et ce qui reste ouvert']],
       gain_line='Votre équipe conformité décide sur pièces, pas sur des assurances.',
       gain=['Chaque nom connu', 'Registres comparés', 'Points ouverts datés']),
  dict(tag='刚果（金）–安哥拉 · 我们的方法 · 尽职调查',
       q='在刚果（金）签约之前：您的合作方真正归谁所有？', q_sub='签约前，每个名字都落实到书面。',
       date='15/02/2027', date_what='安哥拉：登记实际受益人的截止日期',
       ctx1='在安哥拉经营的每家公司，包括外国分支机构，都须在中央登记册上登记其实际受益人。',
       ctx2='仍待明确：登记册的运作规则。', ctx_src='来源：CMS，2026年8月31日 · PwC Portugal，2026年10月2日',
       steps_title='我们的工作方法', steps_sub='签约之前',
       steps=[['股权链', '一直追溯到最顶层的自然人'],
              ['逐国核对登记册', '刚果（金）和刚果（布）的商业登记册；安哥拉由我们的当地合作方协助'],
              ['一份注明日期的档案', '哪些已确认，哪些仍待明确']],
       gain_line='您的合规团队依据文件作决定，而不是依据口头保证。',
       gain=['每个名字都清楚', '登记册已核对', '待定事项有日期'], core='障碍未到，我们先知；\n障碍出现，我们清除。'), hold=1.12)

# Investors 2 · no. 55 · front companies, whole tender cancelled · opening (c) highlighted rule summary
SRC_T = 'Miningmx, 18/12/2026 · SMM, 22/12/2026'
V(('Front-Company-Tender', 'Societes-Ecrans-Appel-Offres'), DI, 'INVEST', 'grad',
  [['law_open', 5.4], ['ctx_big', 4.8], ['step1', 3.4], ['step2', 3.4], ['step3', 3.8], ['gain_pills', 3.8], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='DRC · MINING · SUBCONTRACTING',
       hook='Bidding for DRC mining work? Is your local partner real?',
       doc_head='DRC MINING SUBCONTRACTING RULE · SUMMARY',
       doc_lines=[['An eligible subcontractor is', False], ['at least 51% Congolese-owned,', True],
                  ['and the rule also looks at', False], ['who manages it.', True]],
       law_src='Sources: Miningmx, 18/12/2026 · DRC subcontracting law, art. 6',
       tgt_kicker='DRC SUBCONTRACTING REGULATOR (ARSP)', tgt_big='16/12/2026',
       tgt_text='A whole mining tender cancelled, awards suspended.',
       tgt_note='On suspicion that bidders used front companies.', tgt_src='Sources: ' + SRC_T,
       steps_title='What we check',
       steps=[['Capital', 'At least 51% Congolese, on the trade register and in the bylaws'],
              ['Management', 'Who decides, in fact: board, signing powers, shareholder agreements'],
              ['The regulator’s file', 'Ready before the bid. If it acts, a corrective plan is due within 30 days of notice']],
       gain_line='Your bid stands on documents, not on a name on a form.',
       gain=['Capital checked', 'Management checked', 'File ready']),
  dict(tag='RDC · MINES · SOUS-TRAITANCE',
       hook='Un appel d’offres minier en RDC ? Votre partenaire local est-il réel ?',
       doc_head='RÈGLE DE LA SOUS-TRAITANCE MINIÈRE EN RDC · RÉSUMÉ',
       doc_lines=[['Un sous-traitant éligible est', False], ['détenu à 51 % au moins par des Congolais,', True],
                  ['et la règle regarde aussi', False], ['qui le dirige.', True]],
       law_src='Sources : Miningmx, 18/12/2026 · loi sur la sous-traitance, art. 6',
       tgt_kicker='RÉGULATEUR DE LA SOUS-TRAITANCE (ARSP)', tgt_big='16/12/2026',
       tgt_text='Tout un appel d’offres minier annulé, attributions suspendues.',
       tgt_note='Sur soupçon de sociétés écrans chez les soumissionnaires.', tgt_src='Sources : ' + SRC_T,
       steps_title='Nos vérifications',
       steps=[['Le capital', 'Au moins 51 % congolais, au RCCM et dans les statuts'],
              ['La direction', 'Qui décide, dans les faits : conseil, pouvoirs de signature, pactes d’associés'],
              ['Le dossier du régulateur', 'Prêt avant l’offre. S’il agit, un plan correctif est dû sous 30 jours après la notification']],
       gain_line='Votre offre tient sur des pièces, pas sur un nom dans un formulaire.',
       gain=['Capital vérifié', 'Direction vérifiée', 'Dossier prêt']), hold=1.10)

# ============================== ACTU · 27/12/2026 · Angola beneficial owners ==============================
D = '27-12-2026'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
KZ = '250' + NB + '000 to 50' + NB + 'million' + NB + 'kwanzas'
actu_en = dict(EN, model='ALERTE_CLOCK', hold=1.15, slow=1.0, kicker='ANGOLA · BENEFICIAL OWNERS',
  headline='Your Angolan subsidiary must name its real owners.', cal_head='15/02/2027', count_from=99, count_to=50,
  cal_unit='days left, by our count', date_chip='LAW No. 7/26', open_note='In force since publication, 19/08/2026.',
  ctry_title='Who must register, and what', ctry_src='Sources: ' + SRC_B,
  ctry_size=48, ctry_w=700,
  ctry_rows=['Every private company in Angola, foreign branches included.',
             'Its people: from 25% of capital or votes, or control.',
             'Each change: 15 days. Yearly check: before 31 March.'],
  twin_title='Two dates', twin=[['19/08/2026', 'Law No. 7/26', 'In force on publication'],
                                ['15/02/2027', 'Existing companies', 'End of the 180 days']],
  twin_line='Still open: the register’s own rules.', twin_src='Fines for a company: ' + KZ + ' · Sources: ' + SRC_B,
  tiles_title='What we check first', tiles=[['Your chain', 'Who owns, up to the top'], ['Who is named', 'Each person, from 25% or control'],
                                           ['Filing status', 'Whether filings are already accepted']],
  tiles_note='With our local correspondent in Angola.',
  cta_pre='Comment', cta_kw='ANGOLA', cta_line='Free 15-min call',
  subs=dict(open='Votre filiale angolaise doit nommer ses vrais propriétaires. Loi n.º 7/26, jusqu’au 15/02/2027 : 50 jours selon notre calcul.',
            country='Toute société privée qui opère en Angola, succursales étrangères comprises ; les personnes physiques à partir de 25 % ou du contrôle ; chaque changement sous 15 jours, confirmation annuelle avant le 31 mars.',
            twin='En vigueur depuis le 19/08/2026 ; fin des 180 jours le 15/02/2027. Encore ouvert : les règles du registre.',
            tiles='Votre chaîne de détention, les personnes à nommer, et si les dépôts sont déjà acceptés : avec notre correspondant local.',
            cta='Commentez ANGOLA pour 15 minutes offertes.'),
  out=os.path.join(OUT, f'SmartLawyer_Angola-Beneficial-Owners_EN_{D}_hugo.mp4'))
KZF = '250' + NB + '000 à 50' + NB + 'millions de kwanzas'
actu_fr = dict(FR, model='ALERTE_CLOCK', hold=1.15, slow=1.0, kicker='ANGOLA · BÉNÉFICIAIRES EFFECTIFS',
  headline='Votre filiale angolaise doit nommer ses vrais propriétaires.', cal_head='15/02/2027', count_from=99, count_to=50,
  cal_unit='jours restants, selon notre calcul', date_chip='LOI N.º 7/26', open_note='En vigueur depuis sa publication, le 19/08/2026.',
  ctry_title='Qui doit déclarer, et quoi', ctry_src='Sources : ' + SRC_B,
  ctry_size=46, ctry_w=700,
  ctry_rows=['Toute société privée en Angola, succursales étrangères comprises.',
             'Ses personnes : dès 25 % du capital ou des votes, ou le contrôle.',
             'Chaque changement : 15 jours. Confirmation : avant le 31 mars.'],
  twin_title='Deux dates', twin=[['19/08/2026', 'Loi n.º 7/26', 'En vigueur dès sa publication'],
                                 ['15/02/2027', 'Sociétés existantes', 'Fin des 180 jours']],
  twin_line='Encore ouvert : les règles du registre.', twin_src='Amendes pour une société : ' + KZF + ' · Sources : ' + SRC_B,
  tiles_title='Ce que nous vérifions d’abord', tiles=[['Votre chaîne', 'Qui détient, jusqu’au sommet'], ['Qui est nommé', 'Chaque personne, dès 25 % ou le contrôle'],
                                                     ['L’état des dépôts', 'Si les dépôts sont déjà acceptés']],
  tiles_note='Avec notre correspondant local en Angola.',
  cta_pre='Commentez', cta_kw='ANGOLA', cta_line='15 minutes offertes',
  out=os.path.join(OUT, f'SmartLawyer_Angola-Beneficiaires-Effectifs_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_CLOCK', hold=0.95, slow=1.0, kicker='安哥拉 · 实际受益人',
  headline='您在安哥拉的子公司，必须申报其真正的所有人。', cal_head='15/02/2027', count_from=99, count_to=50,
  cal_unit='按我们的计算，剩余天数', date_chip='第7/26号法律', open_note='自2026年8月19日公布之日起生效。',
  ctry_title='谁须登记，登记什么', ctry_src='来源：CMS，2026年8月31日 · PwC Portugal，2026年10月2日',
  ctry_size=48, ctry_w=700,
  ctry_rows=['在安哥拉经营的所有私营公司，包括外国分支机构。',
             '公司背后的自然人：持股或表决权达25%，或实际控制。',
             '任何变更须在15天内申报；每年3月31日前确认一次。'],
  twin_title='两个日期', twin=[['19/08/2026', '第7/26号法律', '公布之日起生效'],
                              ['15/02/2027', '现有公司', '180天期限届满']],
  twin_line='仍待明确：登记册本身的运作规则。', twin_src='公司罚款：25万至5000万宽扎 · 来源：CMS、PwC Portugal',
  tiles_title='我们首先核查', tiles=[['您的股权链', '谁持股，一直追溯到顶层'], ['须申报的人', '持股达25%或实际控制的每个人'],
                                  ['申报状态', '登记册是否已开始受理']],
  tiles_note='由我们在安哥拉的当地合作方协助。',
  cta_pre='评论', cta_kw='ANGOLA', cta_line='免费15分钟咨询',
  out=os.path.join(WOUT, f'SmartLawyer_Angola-Beneficial-Owners_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 27/12/2026 · ARSP, three proofs before a mining bid ==============================
TEAM_EN = IC['EN']['team']; TEAM_FR = IC['FR']['team']
promo_en = dict(EN, model='SOLUTION_BID', hold=1.06, slow=1.0,
  scene_time='Friday, 4 pm.', scene_what='The mining tender closes.', folder_label='BID FILE', stamp='FRONT?',
  pain1='Your bid rejected because your company', pain2='looks like a front?',
  law1='16/12/2026', law2='Tender cancelled',
  law_note='A whole mining tender, by the DRC subcontracting regulator, on suspicion of front companies. Sources: ' + SRC_T,
  steps_title='Before your next bid:\n3 proofs',
  steps=[['Your capital', 'At least 51% Congolese, on the trade register'],
         ['Your management', 'Bylaws, signing powers and shareholder agreements that match'],
         ['Your ARSP file', 'Complete before the bid']],
  team_title='Smart Lawyer (legal)\n+ First Business Group\n(on the ground)', team=TEAM_EN,
  cta_pre='Comment', cta_kw='ARSP', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_ARSP-Three-Proofs_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_BID', hold=1.06, slow=1.0,
  scene_time='Vendredi, 16 h.', scene_what='L’appel d’offres minier se ferme.', folder_label='DOSSIER D’OFFRE', stamp='FAÇADE ?',
  pain1='Votre offre rejetée parce que votre société', pain2='ressemble à une façade ?',
  law1='16/12/2026', law2='Tout annulé',
  law_note='Un appel d’offres minier entier, par l’ARSP, sur soupçon de sociétés écrans. Sources : ' + SRC_T,
  steps_title='Avant votre offre :\n3 preuves',
  steps=[['Votre capital', 'Au moins 51 % congolais, inscrit au RCCM'],
         ['Votre direction', 'Statuts, pouvoirs de signature et pactes d’associés qui concordent'],
         ['Votre dossier ARSP', 'Complet avant l’offre']],
  team_title='Smart Lawyer (juridique)\n+ First Business Group\n(sur le terrain)', team=TEAM_FR,
  cta_pre='Commentez', cta_kw='ARSP', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_ARSP-Trois-Preuves_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
