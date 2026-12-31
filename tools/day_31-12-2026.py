"""Configs of 31/12/2026 (Videaste, Thursday run).
Investors of Fri 01/01/2027 (UAE + QATAR), Strategist scripts of 31/12:
  A25 "The DRC audit truce ends on 23 January: the tax file we close first" (law_open, opening (c) highlighted text)
  no. 60 "Even QatarEnergy waited for a decree in Angola" (q_open, opening (a) direct question).
Actu of 31/12: AMO, 2% employer + 0.5% employee on gross monthly pay, paid to the FSS (ALERTE_PAY, opening (b)), keyword AMO.
Promo of 31/12: holding, moving SARL shares to the holding (SOLUTION_CHAIN, opening (g) myth / reality), keyword HOLDING.
python3 day_31-12-2026.py OUTDIR, then python3 make_day31.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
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

# ============================== INVESTORS · 01/01/2027 · UAE + QATAR ==============================
DI = '01-01-2027'
SRC_T = 'RTNC, 03/12/2026 · Actualite.cd, 06/12/2026'
# Investors 1 · A25 · the audit truce ends on 23 January · opening (c) highlighted text
V(('Audit-Truce-Ready-File', 'Treve-Controles-Dossier-Pret'), DI, 'INVEST', 'grad',
  [['law_open', 5.0], ['ctx_list', 4.6], ['step1', 2.8], ['step2', 2.8], ['step3', 2.8], ['gain_pills', 3.8], ['core_fade', 3.6], ['cta', 4.6]],
  dict(tag='DRC · TAX · OUR APPROACH',
       hook='The DRC audit truce ends on 23 January. Is your file ready?',
       doc_head='DRC · AUDIT TRUCE · WHAT THE OFFICIAL LETTER SAYS (SUMMARY)',
       doc_lines=[['Routine tax, parafiscal and economic checks', False], ['are paused nationwide', False],
                  ['from 7\xa0December 2026 to 23\xa0January 2027.', True], ['Three exceptions remain.', True]],
       law_src='Sources: ' + SRC_T,
       cost_title='THE 3 EXCEPTIONS',
       costs=['Field checks on standardised invoices', 'Missions already scheduled by the revenue agencies',
              'Special derogation: serious signs of fraud, or urgency'],
       cost_src='Sources: ' + SRC_T,
       steps_title='How we work, before 24 January',
       steps=[['Taxes still due', 'Every return filed, every receipt in the file'],
              ['Invoices tested now', 'Standardised-invoice checks never stopped'],
              ['One file per tax', 'With the agency contact, ready before 24 January']],
       gain_line='When checks restart, your team answers from a ready file.',
       gain=['Full visibility', 'Informed decisions', 'No surprises']),
  dict(tag='RDC · FISCALITÉ · NOTRE APPROCHE',
       hook='La trêve des contrôles finit le 23 janvier. Votre dossier est prêt ?',
       doc_head='RDC · TRÊVE DES CONTRÔLES · CE QUE DIT LA LETTRE OFFICIELLE (RÉSUMÉ)',
       doc_lines=[['Les contrôles fiscaux, parafiscaux et économiques de routine', False], ['sont suspendus sur tout le territoire', False],
                  ['du 7\xa0décembre 2026 au 23\xa0janvier 2027.', True], ['Trois exceptions demeurent.', True]],
       law_src='Sources : ' + SRC_T,
       cost_title='LES 3 EXCEPTIONS',
       costs=['Contrôles de terrain sur la facture normalisée', 'Missions déjà programmées par les régies financières',
              'Dérogation spéciale : indices sérieux de fraude, ou urgence'],
       cost_src='Sources : ' + SRC_T,
       steps_title='Notre méthode, avant le 24 janvier',
       steps=[['Les impôts restent dus', 'Chaque déclaration déposée, chaque reçu au dossier'],
              ['Factures testées dès maintenant', 'Les contrôles de la facture normalisée continuent'],
              ['Un dossier par impôt', 'Avec l’interlocuteur de la régie, prêt avant le 24 janvier']],
       gain_line='Quand les contrôles reprennent, votre équipe répond avec un dossier prêt.',
       gain=['Une visibilité complète', 'Des décisions éclairées', 'Aucune surprise']),
  dict(tag='刚果（金） · 税务 · 我们的方法',
       hook='刚果（金）检查暂停期将于1月23日结束。您的档案准备好了吗？',
       doc_head='刚果（金） · 检查暂停期 · 官方信函内容（摘要）',
       doc_lines=[['例行税务、准税务和经济检查', False], ['在全国范围内暂停', False],
                  ['自2026年12月7日至2027年1月23日。', True], ['仍有三项例外。', True]],
       law_src='来源：RTNC，2026年12月3日 · Actualite.cd，2026年12月6日',
       cost_title='三项例外',
       costs=['标准化发票的现场检查', '税务机关已安排的稽查任务', '特别豁免：有严重欺诈迹象或紧急情况'],
       cost_src='来源：RTNC，2026年12月3日 · Actualite.cd，2026年12月6日',
       steps_title='我们的工作方法：1月24日之前',
       steps=[['税款照常缴纳', '每份申报已提交，每张收据已归档'],
              ['现在就核查发票', '标准化发票检查从未停止'],
              ['每个税种一份档案', '附税务机关联系人，1月24日前备妥']],
       gain_line='检查恢复时，您的团队凭现成档案作答。',
       gain=['全面可见', '决策有据', '没有意外']), hold=1.12)

# Investors 2 · no. 60 · Angola, Block 28, approval by executive decree · opening (a) direct question
SRC_A = 'Club of Mozambique (Reuters), 16/12/2026 · Upstream, 21/12/2026'
V(('Angola-Decree-Before-Closing', 'Angola-Decret-Avant-Conclusion'), DI, 'INVEST', 'tri',
  [['q_open', 4.4], ['ctx_big', 5.0], ['steps_list', 8.6], ['gain_checks', 3.8], ['core_lines', 3.6], ['cta', 4.6]],
  dict(tag='ANGOLA · OIL · WITH A LOCAL CORRESPONDENT',
       q='Buying into an Angolan oil block?', q_sub='When does it really close?',
       tgt_kicker='ANGOLA · BLOCK 28 · DECEMBER 2026', tgt_big='27.5%',
       tgt_text='Azule Energy’s stake transfer to QatarEnergy: approved by executive decree.',
       tgt_note='Azule (BP–Eni) remains operator with 32.5%. Angola is not OHADA.', tgt_src='Sources: ' + SRC_A,
       steps_title='How we work',
       steps=[['Who approves, by which act', 'With our local correspondent, and where it is published'],
              ['A written condition', 'A condition of closing in the purchase agreement'],
              ['Closing after the decree', 'Read word for word before closing']],
       gain_line='Your board plans on the approval step, not on a guess.',
       gain=['Approval mapped', 'Condition written', 'Decree read']),
  dict(tag='ANGOLA · PÉTROLE · AVEC UN CORRESPONDANT LOCAL',
       q='Vous entrez dans un bloc pétrolier angolais ?', q_sub='Quand est-ce vraiment conclu ?',
       tgt_kicker='ANGOLA · BLOC 28 · DÉCEMBRE 2026', tgt_big='27,5 %',
       tgt_text='La cession d’Azule Energy à QatarEnergy : approuvée par décret exécutif.',
       tgt_note='Azule (BP–Eni) reste opérateur avec 32,5 %. L’Angola n’est pas OHADA.', tgt_src='Sources : ' + SRC_A,
       steps_title='Notre méthode',
       steps=[['Qui approuve, par quel acte', 'Avec notre correspondant local, et où c’est publié'],
              ['Une condition écrite', 'Une condition de la conclusion dans le contrat d’achat'],
              ['Conclure après le décret', 'Lu mot à mot avant de conclure']],
       gain_line='Votre conseil planifie sur l’étape d’approbation, pas sur une supposition.',
       gain=['Approbation identifiée', 'Condition écrite', 'Décret lu']), hold=1.12)

# ============================== ACTU · 31/12/2026 · AMO, 2% employer + 0.5% employee ==============================
D = '31-12-2026'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
SRC_M = 'Leganews (decision summary) · RTNC, 08/12/2026 · LePoint.cd, 07/10/2026'
SRC_M_FR = 'Leganews (résumé de la décision) · RTNC, 08/12/2026 · LePoint.cd, 07/10/2026'
actu_en = dict(EN, model='ALERTE_PAY', hold=1.1, slow=1.0, kicker='DRC · PAYROLL · COMPULSORY HEALTH INSURANCE',
  big='+2%', big_size=215, big_label='EMPLOYER SHARE', head1='Your 2027 payroll just got heavier.', head2='AMO',
  slip_title='What it changes on a payslip', slip_head='PAYSLIP · LABOUR CODE STAFF',
  slip_rows=[['Gross monthly pay', '100%', 'n'], ['AMO · employer', '+2%', 'r'], ['AMO · employee, withheld', '−0.5%', 'g'],
             ['Paid to', 'FSS', 'k']],
  src='Decision ARC-CSU of 20/07/2026 · Sources: ' + SRC_M,
  clock_title='When does it start?', clock_start='Collection\nstarts: ?', clock_end='January\npayroll', clock_mid='Start date',
  clock_note='Not official yet. Collection is being prepared.',
  checks_title='What to do now', checks=[['2% in the 2027 budget', 'On every gross salary, every month'],
                                       ['0.5% on the payslip', 'The employee share, withheld and shown'],
                                       ['Ask the FSS', 'The start date, in writing, before January payroll']],
  cta_pre='How many employees? Comment', cta_kw='AMO', cta_line='for a free 15-min call',
  subs=dict(open='Votre masse salariale 2027 vient de prendre 2 % : la part employeur de l’AMO.',
            slip='Salaire brut : 2 % à la charge de l’employeur, 0,5 % retenus au salarié, versés au FSS.',
            clock='La date de départ n’est pas encore officielle. La collecte se prépare.',
            checks='Budgétez les 2 %, montrez les 0,5 % sur le bulletin, demandez la date au FSS par écrit.',
            cta='Combien de salariés ? Commentez AMO pour 15 minutes offertes.'),
  out=os.path.join(OUT, f'SmartLawyer_AMO-Payroll-2027_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_PAY', hold=1.1, slow=1.0, kicker='RDC · PAIE · ASSURANCE MALADIE OBLIGATOIRE',
  big='+2 %', big_size=215, big_label='PART EMPLOYEUR', head1='Votre masse salariale 2027 vient de s’alourdir.', head2='AMO',
  slip_title='Ce qui change sur le bulletin', slip_head='BULLETIN DE PAIE · CODE DU TRAVAIL',
  slip_rows=[['Salaire brut mensuel', '100 %', 'n'], ['AMO · employeur', '+2 %', 'r'], ['AMO · salarié, retenue', '−0,5 %', 'g'],
             ['Versé au', 'FSS', 'k']],
  src='Décision ARC-CSU du 20/07/2026 · Sources : ' + SRC_M_FR,
  clock_title='Quand cela commence-t-il ?', clock_start='Début de la\ncollecte : ?', clock_end='Paie de\njanvier', clock_mid='Date de départ',
  clock_note='Pas encore officielle. La collecte se prépare.',
  checks_title='À faire maintenant', checks=[['2 % au budget 2027', 'Sur chaque salaire brut, chaque mois'],
                                           ['0,5 % sur le bulletin', 'La part du salarié, retenue et affichée'],
                                           ['Interrogez le FSS', 'La date de départ, par écrit, avant la paie de janvier']],
  cta_pre='Combien de salariés ? Commentez', cta_kw='AMO', cta_line='pour 15 minutes offertes',
  out=os.path.join(OUT, f'SmartLawyer_AMO-Paie-2027_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_PAY', hold=1.05, slow=1.0, kicker='刚果（金） · 工资 · 强制医疗保险',
  big='+2%', big_size=215, big_label='雇主承担', head1='您2027年的工资成本增加了。', head2='AMO',
  slip_title='工资单上的变化', slip_head='工资单 · 适用《劳动法》的员工',
  slip_rows=[['月工资总额', '100%', 'n'], ['AMO · 雇主', '+2%', 'r'], ['AMO · 员工，代扣', '−0.5%', 'g'], ['缴纳给', 'FSS', 'k']],
  src='ARC-CSU 2026年7月20日决定 · 来源：Leganews（决定摘要） · RTNC，2026年12月8日 · LePoint.cd，2026年10月7日',
  clock_title='何时开始？', clock_start='征收开始：？', clock_end='1月发薪', clock_mid='开始日期',
  clock_note='尚未正式公布。征收工作正在准备中。',
  checks_title='现在该做什么', checks=[['2%列入2027年预算', '按每份工资总额，每月计算'],
                                    ['0.5%显示在工资单上', '员工部分，代扣并列明'],
                                    ['询问FSS', '书面确认开始日期，在1月发薪之前']],
  cta_pre='您有多少员工？请评论', cta_kw='AMO', cta_line='预约15分钟免费通话',
  out=os.path.join(WOUT, f'SmartLawyer_AMO-Payroll-2027_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 31/12/2026 · holding, moving shares to the holding ==============================
SRC_H = 'OHADA Uniform Act on commercial companies, art. 317 and 319'
SRC_H_FR = 'Acte uniforme OHADA sur les sociétés commerciales, art. 317 et 319'
promo_en = dict(EN, model='SOLUTION_CHAIN', hold=1.06, slow=1.0,
  myth_lbl='MYTH', myth='I signed, so my shares now belong to my holding.',
  real_lbl='REALITY', reality='Signed is not transferred. In an OHADA SARL, three steps make it count.', real_src=SRC_H,
  rule_kicker='HOLDING · OHADA SARL', rule_big='Art. 317 and 319',
  rule_text='Written transfer, served on the company, then the RCCM.', src=SRC_H,
  steps_title='Your shares to your holding:\n3 steps', top_box='YOUR SARL', bot_box='YOUR HOLDING',
  steps=[['Partners’ consent', 'The holding is a third party: holders of 3/4 of the shares agree, unless the articles say otherwise'],
         ['A written transfer', 'Served on the company'],
         ['Articles and RCCM', 'Amended articles and RCCM filing: now it binds third parties']],
  team_title='Smart Lawyer (legal)\n+ First Business Group\n(on the ground)', team=IC['EN']['team'],
  cta_pre='Comment', cta_kw='HOLDING', cta_line='Free 15-min consultation', cta_price='Price on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Holding-Shares-Transfer_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_CHAIN', hold=1.06, slow=1.0,
  myth_lbl='IDÉE REÇUE', myth='J’ai signé, donc mes parts appartiennent à ma holding.',
  real_lbl='RÉALITÉ', reality='Signé n’est pas transféré. En SARL OHADA, trois étapes rendent la cession effective.', real_src=SRC_H_FR,
  rule_kicker='HOLDING · SARL OHADA', rule_big='Art. 317 et 319',
  rule_text='Cession écrite, signifiée à la société, puis le RCCM.', src=SRC_H_FR,
  steps_title='Vos parts vers votre holding :\n3 étapes', top_box='VOTRE SARL', bot_box='VOTRE HOLDING',
  steps=[['Accord des associés', 'La holding est un tiers : les détenteurs des 3/4 des parts acceptent, sauf statuts contraires'],
         ['Une cession écrite', 'Signifiée à la société'],
         ['Statuts et RCCM', 'Statuts modifiés et publicité au RCCM : la cession devient opposable aux tiers']],
  team_title='Smart Lawyer (juridique)\n+ First Business Group\n(sur le terrain)', team=IC['FR']['team'],
  cta_pre='Commentez', cta_kw='HOLDING', cta_line='Consultation gratuite de 15 min', cta_price='Prix sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Holding-Cession-Parts_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
