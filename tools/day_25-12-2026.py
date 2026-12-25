"""Configs of 25/12/2026 (Videaste, Friday run).
Investors of Sat 26/12/2026 (CHINA), Strategist scripts of 25/12:
  A19 "Signed abroad, performed in the DRC: three checks before the contract is final" (big_open, opening (b))
  no. 7 "The DRC standardised invoice" (scene_open, opening (d)).
Actu of 25/12: tenants after the Kinshasa rains, Law No. 15/025 of 31/12/2015 (ALERTE_LEASE, opening (c)), no keyword (mourning).
Promo of 25/12: OHADA debt recovery, unpaid 2026 invoice (SOLUTION_PAPERS, opening (f)).
python3 day_25-12-2026.py OUTDIR, then python3 make_day25.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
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


# ============================== INVESTORS · 26/12/2026 · CHINA ==============================
DI = '26-12-2026'
SRC_ARSP = 'ARSP, decision 044, 21/12/2026 · actualite.cd, 22/12/2026'
SRC_ARSP_FR = 'ARSP, décision 044, 21/12/2026 · actualite.cd, 22/12/2026'
# Investors 1 · A19 · signed abroad · opening (b) giant figure
V(('Signed-Abroad-Three-Checks', 'Signe-A-L-Etranger'), DI, 'INVEST', 'arcs',
  [['big_open', 4.4], ['ctx_card', 5.0], ['steps_cards', 8.6], ['gain_icons', 3.8], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='DRC · OUR APPROACH · CONTRACTS', big_txt='22', big_label='ineligible subcontractors',
       q='Your contract is signed abroad. Will it hold in the DRC?',
       date='21/12/2026', date_what='ARSP decision 044: a Lualaba mine must end its contracts with 22 ineligible subcontractors.',
       ctx1='The contracts were signed.', ctx2='The check came later.', ctx_src='Sources: ' + SRC_ARSP,
       steps_title='What we check', steps_sub='Before the contract is final',
       steps=[['Who signs', 'The local company that performs the work, registered at the trade register'],
              ['Each subcontractor', 'Eligible with the regulator (ARSP), before the first invoice'],
              ['The dispute route', 'OHADA arbitration and mediation apply since 2018: seat and rules named']],
       gain_line='You sign once, with the checks done before, not after.',
       gain=['Right signatory', 'Eligible partners', 'Clear route']),
  dict(tag='RDC · NOTRE APPROCHE · CONTRATS', big_txt='22', big_label='sous-traitants non éligibles',
       q='Votre contrat est signé à l’étranger. Tiendra-t-il en RDC ?',
       date='21/12/2026', date_what='Décision ARSP 044 : une mine du Lualaba doit résilier ses contrats avec 22 sous-traitants non éligibles.',
       ctx1='Les contrats étaient signés.', ctx2='La vérification est venue après.', ctx_src='Sources : ' + SRC_ARSP_FR,
       steps_title='Ce que nous vérifions', steps_sub='Avant que le contrat soit définitif',
       steps=[['Qui signe', 'La société locale qui exécute les travaux, immatriculée au registre du commerce'],
              ['Chaque sous-traitant', 'Éligible auprès du régulateur (ARSP), avant la première facture'],
              ['La voie des litiges', 'Arbitrage et médiation OHADA en vigueur depuis 2018 : siège et règlement nommés']],
       gain_line='Vous signez une fois, avec les vérifications faites avant, pas après.',
       gain=['Bon signataire', 'Partenaires éligibles', 'Voie claire']),
  dict(tag='刚果（金） · 我们的方法 · 合同', big_txt='22', big_label='家分包商被认定不合格',
       q='您的合同在国外签署。它在刚果（金）站得住吗？',
       date='21/12/2026', date_what='分包监管机构ARSP第044号决定：卢阿拉巴省一座矿山须终止与22家不合格分包商的合同。',
       ctx1='合同已经签署。', ctx2='核查却在签约之后。', ctx_src='来源：ARSP第044号决定，2026年12月21日 · actualite.cd，2026年12月22日',
       steps_title='我们核查什么', steps_sub='在合同最终确定之前',
       steps=[['谁来签约', '实际履约、已在商业登记处注册的当地公司'],
              ['每家分包商', '在首张发票之前，确认其在分包监管机构ARSP的资格'],
              ['争议解决途径', 'OHADA仲裁与调解自2018年起适用：写明仲裁地和规则']],
       gain_line='您只签一次，所有核查都在签约之前完成。',
       gain=['签约主体正确', '合作方合格', '途径清晰']))

# Investors 2 · no. 7 · standardised invoice · opening (d) concrete scene
SRC_V = 'Mediacongo, 12/05/2026 · actualite.cd, 13/05/2026'
V(('Standardised-Invoice-VAT', 'Facture-Normalisee-TVA'), DI, 'INVEST', 'grad',
  [['scene_open', 4.8], ['ctx_big', 5.0], ['step1', 2.8], ['step2', 2.8], ['step3', 2.8], ['gain_pills', 3.8], ['core_lines', 3.6], ['cta', 4.6]],
  dict(tag='DRC · TAX · VAT',
       scene=[['Monday, Lubumbashi.', [201, 162, 39], 'Bold', 50], ['Your supplier’s invoice arrives.', [247, 244, 236], 'Black', 84],
              ['Not issued through an approved device.', [247, 244, 236], 'ExtraBold', 60], ['Can you deduct the VAT on it?', [201, 162, 39], 'Black', 70]],
       scene_first=2, scene_icon='strike', strike_text='VAT deduction', scene_src='Sources: ' + SRC_V,
       tgt_kicker='DRC · VAT · SINCE THE FILING OF', tgt_big='15/05/2026',
       tgt_text='No compliant standardised invoice, no VAT deduction.',
       tgt_note='Invoices issued through approved devices or systems: DEF, SFE, e-DEF.',
       tgt_src='Sources: ' + SRC_V,
       steps_title='How we work',
       steps=[['Your invoices', 'An approved device, before your first invoice'],
              ['Each supplier', 'A standardised invoice before you pay'],
              ['Each month', 'Invoices reconciled with the VAT return before filing']],
       gain_title='WHAT YOU GAIN', gain_line='Your VAT position, documented invoice by invoice.',
       gain=['Deductions documented', 'Suppliers checked', 'No surprise at filing']),
  dict(tag='RDC · FISCALITÉ · TVA',
       scene=[['Lundi, Lubumbashi.', [201, 162, 39], 'Bold', 50], ['La facture de votre fournisseur arrive.', [247, 244, 236], 'Black', 80],
              ['Elle n’est pas émise par un dispositif agréé.', [247, 244, 236], 'ExtraBold', 58], ['Sa TVA est-elle déductible ?', [201, 162, 39], 'Black', 70]],
       scene_first=2, scene_icon='strike', strike_text='Déduction de TVA', scene_src='Sources : ' + SRC_V,
       tgt_kicker='RDC · TVA · DEPUIS LA DÉCLARATION DU', tgt_big='15/05/2026',
       tgt_text='Sans facture normalisée conforme, pas de déduction de TVA.',
       tgt_note='Factures émises par des dispositifs ou systèmes agréés : DEF, SFE, e-DEF.',
       tgt_src='Sources : ' + SRC_V,
       steps_title='Notre méthode',
       steps=[['Vos factures', 'Un dispositif agréé, avant votre première facture'],
              ['Chaque fournisseur', 'Une facture normalisée avant paiement'],
              ['Chaque mois', 'Factures rapprochées de la déclaration de TVA avant dépôt']],
       gain_title='CE QUE VOUS GAGNEZ', gain_line='Votre TVA documentée, facture par facture.',
       gain=['Déductions documentées', 'Fournisseurs vérifiés', 'Aucune surprise au dépôt']))

# ============================== ACTU · 25/12/2026 · tenants after the rains ==============================
D = '25-12-2026'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
actu_en = dict(EN, model='ALERTE_LEASE', hold=1.08, slow=1.0,
  hook='Your rented home was hit by the rains? Here is the law.',
  doc_head='LAW No. 15/025 OF 31/12/2015 · SUMMARY',
  doc_lines=[['The lease ends if the home is lost, or made uninhabitable by force majeure.', True],
             ['Major repairs are the landlord’s.', True],
             ['The deposit is returned at the end of the lease.', True]],
  doc_src='Law No. 15/025 of 31/12/2015, art. 11, 13, 18, 19 and 28',
  toll_pre='First, our thoughts are with the families.', toll_big='115 dead\n12 missing',
  toll_note='Provisional toll, 24/12/2026, after the rains of 21 to 24 December',
  toll_src='Sources: actualite.cd, 24/12/2026 · Mediacongo, 24/12/2026',
  pt_kicker='WHAT THE LAW SAYS',
  points=[['1', 'ART. 28', 'Home lost or uninhabitable: the lease ends.', 'Force majeure that made the home uninhabitable ends the lease.'],
          ['2', 'ART. 11 & 13', 'Major repairs: the landlord.', 'Damage from wear or construction defects is not yours to repair. Inform the landlord.'],
          ['3', 'ART. 18 & 19', 'Deposit: 3 months’ rent at most.', 'Returned when the lease ends, minus what you owe.']],
  dc_title='Today',
  docs=['Dated photos', 'A written message to your landlord', 'Every rent receipt kept'],
  end_line='Share this with a tenant you know.', end_note='The law does not provide for a rent suspension.',
  subs={'open': 'Votre maison louée a été touchée par les pluies ? Voici la loi n° 15/025 du 31/12/2015.',
        'toll': 'D’abord, nos pensées vont aux familles. Bilan provisoire au 24/12 : 115 morts, 12 disparus.',
        'pt1': 'Maison perdue ou rendue inhabitable par force majeure : le bail prend fin (art. 28).',
        'pt2': 'Grosses réparations : le bailleur. Usure et malfaçons ne sont pas à votre charge. Prévenez le bailleur.',
        'pt3': 'Garantie : trois mois de loyer au plus, rendue à la fin du bail, moins ce que vous devez.',
        'docs': 'Aujourd’hui : photos datées, un écrit au bailleur, tous vos reçus de loyer.',
        'end': 'Partagez à un proche locataire. La loi ne prévoit pas de suspension du loyer.'},
  out=os.path.join(OUT, f'SmartLawyer_Rented-Home-Rains_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_LEASE', hold=1.08, slow=1.0,
  hook='Votre maison louée a été touchée par les pluies ? Voici la loi.',
  doc_head='LOI N° 15/025 DU 31/12/2015 · RÉSUMÉ',
  doc_lines=[['Le bail prend fin si la maison est perdue, ou rendue inhabitable par force majeure.', True],
             ['Les grosses réparations sont à la charge du bailleur.', True],
             ['La garantie est rendue à la fin du bail.', True]],
  doc_src='Loi n° 15/025 du 31/12/2015, art. 11, 13, 18, 19 et 28',
  toll_pre='D’abord, nos pensées vont aux familles.', toll_big='115 morts\n12 disparus',
  toll_note='Bilan provisoire du 24/12/2026, après les pluies du 21 au 24 décembre',
  toll_src='Sources : actualite.cd, 24/12/2026 · Mediacongo, 24/12/2026',
  pt_kicker='CE QUE DIT LA LOI',
  points=[['1', 'ART. 28', 'Maison perdue ou inhabitable : le bail prend fin.', 'La force majeure qui a rendu la maison inhabitable met fin au bail.'],
          ['2', 'ART. 11 ET 13', 'Grosses réparations : le bailleur.', 'Les dégâts dus à l’usure ou aux malfaçons ne sont pas à votre charge. Prévenez le bailleur.'],
          ['3', 'ART. 18 ET 19', 'Garantie : 3 mois de loyer au plus.', 'Rendue à la fin du bail, moins ce que vous devez.']],
  dc_title='Aujourd’hui',
  docs=['Des photos datées', 'Un écrit au bailleur', 'Chaque reçu de loyer gardé'],
  end_line='Partagez à un proche locataire.', end_note='La loi ne prévoit pas de suspension du loyer.',
  out=os.path.join(OUT, f'SmartLawyer_Maison-Louee-Pluies_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_LEASE', hold=0.95, slow=1.0,
  hook='您租住的房屋被暴雨损坏？请看法律规定。',
  doc_head='2015年12月31日第15/025号法律 · 摘要',
  doc_lines=[['房屋灭失，或因不可抗力无法居住，租约即告终止。', True],
             ['重大维修由出租人负责。', True],
             ['租约结束时退还押金。', True]],
  doc_src='2015年12月31日第15/025号法律，第11、13、18、19和28条',
  toll_pre='首先，向遇难者家属致哀。', toll_big='115人遇难\n12人失踪',
  toll_note='2026年12月24日临时统计，12月21日至24日降雨之后',
  toll_src='来源：actualite.cd，2026年12月24日 · Mediacongo，2026年12月24日',
  pt_kicker='法律怎么说',
  points=[['1', '第28条', '房屋灭失或无法居住：租约终止。', '不可抗力致使房屋无法居住的，租约终止。'],
          ['2', '第11条和第13条', '重大维修：由出租人负责。', '因老化或施工缺陷造成的损坏，不由您维修。请通知出租人。'],
          ['3', '第18条和第19条', '押金：最多三个月租金。', '租约结束时退还，扣除您应付的款项。']],
  dc_title='今天就做',
  docs=['拍摄注明日期的照片', '书面通知出租人', '保留每一张租金收据'],
  end_line='请转发给您认识的租户。', end_note='法律没有规定暂停支付租金。',
  out=os.path.join(WOUT, f'SmartLawyer_Rented-Home-Rains_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 25/12/2026 · OHADA debt recovery ==============================
SRC_O = 'OHADA, 16/11/2023 · L’Essentiel Droits africains des affaires, 01/12/2023'
TEAM_EN = IC['EN']['team']; TEAM_FR = IC['FR']['team']
promo_en = dict(EN, model='SOLUTION_PAPERS', hold=1.06, slow=1.0,
  top_chip='WAITING', pain1='A 2026 invoice still unpaid.', top_note='Reminders by phone. Nothing in writing.',
  bot_chip='IN WRITING', pain2='A file with three papers.', bot_note='Same OHADA law in Kinshasa and Brazzaville.',
  law_kicker='OHADA · DEBT RECOVERY', law_big='Revised in Kinshasa on 17/10/2023',
  law_note='Uniform Act on simplified recovery procedures · ' + SRC_O,
  check_title='Three papers',
  steps=[['Signed contract or purchase order', 'What was agreed'],
         ['Delivery note signed by your client', 'What was delivered'],
         ['A dated formal demand', 'With proof of receipt']],
  team_title='Smart Lawyer (legal)\n+ First Business Group\n(on the ground)', team=TEAM_EN,
  cta_pre='Comment', cta_kw='DEBT', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Unpaid-Invoice-OHADA_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_PAPERS', hold=1.06, slow=1.0,
  top_chip='EN ATTENTE', pain1='Une facture de 2026 toujours impayée.', top_note='Des relances au téléphone. Rien par écrit.',
  bot_chip='PAR ÉCRIT', pain2='Un dossier de trois papiers.', bot_note='Même droit OHADA à Kinshasa et à Brazzaville.',
  law_kicker='OHADA · RECOUVREMENT', law_big='Révisé à Kinshasa le 17/10/2023',
  law_note='Acte uniforme sur les procédures simplifiées de recouvrement · ' + SRC_O,
  check_title='Trois papiers',
  steps=[['Contrat ou bon de commande signé', 'Ce qui a été convenu'],
         ['Bon de livraison signé par le client', 'Ce qui a été livré'],
         ['Une mise en demeure datée', 'Avec preuve de réception']],
  team_title='Smart Lawyer (juridique)\n+ First Business Group\n(sur le terrain)', team=TEAM_FR,
  cta_pre='Commentez', cta_kw='DETTE', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Facture-Impayee-OHADA_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
