"""Configs of 26/12/2026 (Videaste, Saturday run).
Investors of Sun 27/12/2026 (RUSSIA), Strategist scripts of 26/12:
  A20 "Before the asset, the holding: the rules we check on your holding company" (split_open, opening (f))
  no. 35 "Payments into the DRC: a route every bank can document" (dl_open, opening (e) countdown).
Actu of 26/12: Angola holding companies (SGPS), Decree 5/26, 180 days (ALERTE_HOLD, opening (b)), keyword HOLDING, out from 27/12.
Promo of 26/12: digital authorisation + provider due diligence (SOLUTION_DIGI, opening (g)), keyword DIGITAL / NUMERIQUE.
python3 day_26-12-2026.py OUTDIR, then python3 make_day26.py <json>   (VIDEO_LANG=ZH for the _ZH files)."""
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


# ============================== INVESTORS · 27/12/2026 · RUSSIA ==============================
DI = '27-12-2026'
SRC_H = 'CMS, 06/08/2026 · PwC, 30/07/2026'
# Investors 1 · A20 · holding first · opening (f) before / after split screen
V(('Holding-Before-Asset', 'Holding-Avant-Actif'), DI, 'INVEST', 'lines',
  [['split_open', 4.8], ['ctx_big', 4.8], ['steps_frise', 8.8], ['gain_center', 3.6], ['core_zoom', 3.4], ['cta', 4.6]],
  dict(tag='DRC–ANGOLA · OUR APPROACH · HOLDINGS',
       top_chip='WHAT IS USUALLY CHECKED', top='The asset.', top_note='The mine, the licence, the contracts.',
       bot_chip='WHAT WE CHECK FIRST', bot='The holding above it.', bot_note='Its own law. Its own rules.',
       tgt_kicker='ANGOLA · IN FORCE SINCE', tgt_big='30/07/2026',
       tgt_text='180 days for existing holding companies to comply.',
       tgt_note='The rule targets the holding, not the asset.', tgt_src='Sources: ' + SRC_H,
       steps_title='How we work',
       steps=[['Which law governs each holding', 'OHADA law in the DRC and Congo. Angolan law in Angola, with our local correspondent.'],
              ['What that law asks of the holding', 'In Angola: exclusive purpose, capital-markets regulator, external auditor.'],
              ['A dated plan: confirmed / open', 'Here, the exact end of the 180 days is still to be confirmed.']],
       gain_line='The whole structure in view, not only the asset.',
       gain=['Each law mapped', 'Each rule listed', 'Open points dated']),
  dict(tag='RDC–ANGOLA · NOTRE APPROCHE · HOLDINGS',
       top_chip='CE QUI EST SOUVENT VÉRIFIÉ', top='L’actif.', top_note='La mine, le permis, les contrats.',
       bot_chip='CE QUE NOUS VÉRIFIONS D’ABORD', bot='La holding au-dessus.', bot_note='Son propre droit. Ses propres règles.',
       tgt_kicker='ANGOLA · EN VIGUEUR DEPUIS LE', tgt_big='30/07/2026',
       tgt_text='180 jours pour que les holdings existantes se conforment.',
       tgt_note='La règle vise la holding, pas l’actif.', tgt_src='Sources : ' + SRC_H,
       steps_title='Notre méthode',
       steps=[['Le droit qui régit chaque holding', 'Droit OHADA en RDC et au Congo. Droit angolais en Angola, avec notre correspondant local.'],
              ['Ce que ce droit exige de la holding', 'En Angola : objet exclusif, régulateur des marchés de capitaux, auditeur externe.'],
              ['Un plan daté : sûr / ouvert', 'Ici, la fin exacte des 180 jours reste à confirmer.']],
       gain_line='Toute la structure en vue, pas seulement l’actif.',
       gain=['Chaque droit identifié', 'Chaque règle listée', 'Points ouverts datés']),
  dict(tag='刚果（金）–安哥拉 · 我们的方法 · 控股公司',
       top_chip='通常核查的', top='资产本身。', top_note='矿山、许可证、合同。',
       bot_chip='我们首先核查的', bot='资产之上的控股公司。', bot_note='它适用的法律，它自己的规则。',
       tgt_kicker='安哥拉 · 生效日期', tgt_big='30/07/2026',
       tgt_text='现有控股公司须在180天内合规。',
       tgt_note='该规定针对控股公司，而非资产。', tgt_src='来源：CMS，2026年8月6日 · PwC，2026年7月30日',
       steps_title='我们的工作方法',
       steps=[['每家控股公司适用哪部法律', '刚果（金）和刚果（布）适用OHADA法律；安哥拉适用安哥拉法律，由我们的当地合作方协助。'],
              ['该法律对控股公司本身有何要求', '在安哥拉：专属经营范围、资本市场监管机构、外部审计师。'],
              ['一份注明日期的计划：已确认／待确认', '此处，180天的确切截止日仍待确认。']],
       gain_line='整个架构，一目了然。',
       gain=['法律逐一明确', '规则逐条列出', '待定事项注明日期']), hold=1.10)

# Investors 2 · no. 35 · documented payments · opening (e) countdown
SRC_P = 'Mediacongo, 10/04/2026 · Capmad, 16/11/2026'
V(('Documented-Payments', 'Paiements-Documentes'), DI, 'INVEST', 'tri',
  [['dl_open', 5.0], ['ctx_list', 4.0], ['steps_outline', 8.8], ['ctx_card', 4.0], ['gain_pills', 3.8], ['core_fade', 3.6], ['cta', 4.6]],
  dict(tag='DRC · COMPLIANCE · PAYMENTS',
       dl_kicker='Can every bank in your chain document your DRC payment?', dl_big='103', dl_unit='DAYS',
       dl_text='until 9 April 2027: no more foreign-currency cash for goods and services.',
       today_frac=.03, tl_start='27/12/2026', tl_end='09/04/2027', tl_today='Today', dl_src='Sources: ' + SRC_P,
       cost_title='What remains', costs=['Bank transfer', 'Card and payment terminal', 'Mobile money'], cost_src='Sources: ' + SRC_P,
       steps_title='How we work',
       steps=[['Same entities', 'Contract, invoice and bank account name the same companies.'],
              ['One file per payment', 'Contract, standardised invoice, purpose of the transfer.'],
              ['Cash to bank channels', 'Local wages and suppliers moved before 9 April 2027.']],
       date='Still open', date_what='No implementing text has been published yet.',
       ctx1='We follow it.', ctx2='We tell you when it is published.', ctx_src='Status checked on 26/12/2026',
       gain_line='Every payment explained before a bank asks.',
       gain=['Same names', 'One file each', 'No cash left']),
  dict(tag='RDC · CONFORMITÉ · PAIEMENTS',
       dl_kicker='Chaque banque de la chaîne peut-elle documenter votre paiement en RDC ?', dl_big='103', dl_unit='JOURS',
       dl_text='jusqu’au 9 avril 2027 : plus d’espèces en devises pour les biens et services.',
       today_frac=.03, tl_start='27/12/2026', tl_end='09/04/2027', tl_today='Aujourd’hui', dl_src='Sources : ' + SRC_P,
       cost_title='Ce qui reste possible', costs=['Le virement', 'La carte et le terminal de paiement', 'Le mobile money'], cost_src='Sources : ' + SRC_P,
       steps_title='Notre méthode',
       steps=[['Les mêmes entités', 'Contrat, facture et compte bancaire désignent les mêmes sociétés.'],
              ['Un dossier par paiement', 'Contrat, facture normalisée, objet du virement.'],
              ['Des espèces à la banque', 'Salaires et fournisseurs locaux basculés avant le 9 avril 2027.']],
       date='Encore ouvert', date_what='Aucun texte d’application n’est encore publié.',
       ctx1='Nous le suivons.', ctx2='Nous vous le dirons dès sa publication.', ctx_src='Point vérifié le 26/12/2026',
       gain_line='Chaque paiement expliqué avant qu’une banque le demande.',
       gain=['Mêmes noms', 'Un dossier chacun', 'Plus d’espèces']), hold=1.08)

# ============================== ACTU · 26/12/2026 · Angola holding companies ==============================
D = '26-12-2026'
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
ZH = dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见')
SRC_A = 'CMS, 06/08/2026 · PwC, 30/07/2026 · Forbes África Lusófona, 22/08/2026'
KZ = '500' + NB + 'M' + NB + 'Kz'
actu_en = dict(EN, model='ALERTE_HOLD', hold=1.08, slow=1.0,
  kicker='ANGOLA · HOLDING COMPANIES', big='180', big_label='DAYS',
  head1='Your holding company in Angola has until late January.', head2='DECREE 5/26',
  dec_kicker='PRESIDENTIAL LEGISLATIVE DECREE No. 5/26 · IN FORCE SINCE', dec_date='30/07/2026',
  dec_what='Existing holding companies have 180 days to comply.',
  dec_note='By our count: around late January 2027.', src='Sources: ' + SRC_A,
  pt_kicker='WHAT THE REGIME REQUIRES',
  points=[['1', 'PURPOSE', 'Managing shareholdings, and nothing else.', 'An exclusive purpose for the holding company.'],
          ['2', 'CMC', 'Registered with the Capital Markets Commission.', 'An external auditor and an annual inventory of holdings.'],
          ['3', 'IF NOT', 'Fines up to ' + KZ + '.', 'And a court can dissolve the company.']],
  end_line='Is your holding covered?', end_note='We check it with our local correspondent in Angola.',
  cta_pre='Comment', cta_kw='HOLDING', cta_line='Free 15-min call',
  subs={'open': 'Votre holding en Angola a jusqu’à fin janvier. Décret n.º\xa05/26, 180 jours.',
        'decision': 'En vigueur depuis le 30/07/2026 : 180 jours pour les holdings existantes. Selon notre calcul, vers fin janvier 2027.',
        'pt1': 'Un : la holding gère des participations, et rien d’autre.',
        'pt2': 'Deux : enregistrement à la Commission des marchés de capitaux (CMC), auditeur externe, inventaire annuel.',
        'pt3': 'Trois : sinon, amendes jusqu’à 500 millions de kwanzas, et dissolution judiciaire possible.',
        'end': 'Votre holding est-elle visée ? Nous le vérifions avec notre correspondant local en Angola.',
        'cta': 'Commentez HOLDING pour 15 minutes offertes.'},
  out=os.path.join(OUT, f'SmartLawyer_Angola-Holding-180-Days_EN_{D}_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_HOLD', hold=1.08, slow=1.0,
  kicker='ANGOLA · SOCIÉTÉS HOLDING', big='180', big_label='JOURS',
  head1='Votre holding en Angola a jusqu’à fin janvier.', head2='DÉCRET 5/26',
  dec_kicker='DÉCRET LÉGISLATIF PRÉSIDENTIEL N.º 5/26 · EN VIGUEUR DEPUIS LE', dec_date='30/07/2026',
  dec_what='Les holdings existantes ont 180 jours pour se mettre en règle.',
  dec_note='Selon notre calcul : vers fin janvier 2027.', src='Sources : ' + SRC_A,
  pt_kicker='CE QUE LE RÉGIME EXIGE',
  points=[['1', 'OBJET', 'Gérer des participations, et rien d’autre.', 'Un objet exclusif pour la société holding.'],
          ['2', 'CMC', 'Enregistrée à la Commission des marchés de capitaux.', 'Un auditeur externe et un inventaire annuel des participations.'],
          ['3', 'SINON', 'Amendes jusqu’à ' + KZ + '.', 'Et un juge peut dissoudre la société.']],
  end_line='Votre holding est-elle visée ?', end_note='Nous le vérifions avec notre correspondant local en Angola.',
  cta_pre='Commentez', cta_kw='HOLDING', cta_line='15 minutes offertes',
  out=os.path.join(OUT, f'SmartLawyer_Holding-Angola-180-Jours_FR_{D}_hugo.mp4'))
actu_zh = dict(ZH, model='ALERTE_HOLD', hold=0.95, slow=1.0,
  kicker='安哥拉 · 控股公司', big='180', big_label='天',
  head1='您在安哥拉的控股公司，期限至一月底。', head2='第5/26号法令',
  dec_kicker='第5/26号总统立法法令 · 生效日期', dec_date='30/07/2026',
  dec_what='现有控股公司须在180天内合规。',
  dec_note='按我们的计算：约在2027年1月底。', src='来源：CMS，2026年8月6日 · PwC，2026年7月30日 · Forbes África Lusófona，2026年8月22日',
  pt_kicker='该制度的要求',
  points=[['1', '经营范围', '只管理股权，别无他业。', '控股公司须为专属经营范围。'],
          ['2', 'CMC', '在资本市场委员会登记。', '聘请外部审计师，每年申报持股清单。'],
          ['3', '否则', '罚款最高5亿宽扎。', '法院还可解散该公司。']],
  end_line='您的控股公司是否适用？', end_note='我们与安哥拉当地合作方一起为您核实。',
  cta_pre='评论', cta_kw='HOLDING', cta_line='免费15分钟咨询',
  out=os.path.join(WOUT, f'SmartLawyer_Angola-Holding-180-Days_ZH_{D}_hugo.mp4'))

# ============================== PROMO · 26/12/2026 · digital authorisation + provider due diligence ==============================
SRC_N = 'Leganet (Y. Yemba Olela) · Droit Médias Finance, 20/03/2026'
TEAM_EN = IC['EN']['team']; TEAM_FR = IC['FR']['team']
promo_en = dict(EN, model='SOLUTION_DIGI', hold=1.06, slow=1.0,
  myth_lbl='MYTH', myth='My digital provider only needs a trade-register extract.',
  real_lbl='REALITY', reality='Since 1 July 2026, covered digital activities also need an authorisation.',
  real_src='Sources: ' + SRC_N,
  rule_kicker='DRC · DIGITAL CODE', rule_big='Ordinance-Law No. 23/010',
  rule_text='Of 13/03/2023 · ministerial order applicable since 01/07/2026', src='Sources: ' + SRC_N,
  steps_title='Before you sign: 3 checks', tab='CHECK',
  steps=[['Trade register', 'Its RCCM extract'],
         ['Authorisation', 'Digital since 01/07/2026, and the central bank (BCC) if it collects your payments'],
         ['The contract', 'Where your data sits, and how you get it back']],
  team_title='Smart Lawyer (legal)\n+ First Business Group\n(on the ground)', team=TEAM_EN,
  cta_pre='Comment', cta_kw='DIGITAL', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Digital-Provider-Check_EN_{D}_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_DIGI', hold=1.06, slow=1.0,
  myth_lbl='IDÉE REÇUE', myth='Mon prestataire numérique n’a besoin que d’un RCCM.',
  real_lbl='RÉALITÉ', reality='Depuis le 1er juillet 2026, les activités numériques visées demandent aussi une autorisation.',
  real_src='Sources : ' + SRC_N,
  rule_kicker='RDC · CODE DU NUMÉRIQUE', rule_big='Ordonnance-loi n° 23/010',
  rule_text='Du 13/03/2023 · arrêté ministériel applicable depuis le 01/07/2026', src='Sources : ' + SRC_N,
  steps_title='Avant de signer : 3 vérifications', tab='VÉRIFICATION',
  steps=[['Le registre', 'Son extrait RCCM'],
         ['L’autorisation', 'Numérique depuis le 01/07/2026, et de la BCC s’il encaisse vos paiements'],
         ['Le contrat', 'Où sont vos données, et comment les récupérer']],
  team_title='Smart Lawyer (juridique)\n+ First Business Group\n(sur le terrain)', team=TEAM_FR,
  cta_pre='Commentez', cta_kw='NUMÉRIQUE', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, f'SmartLawyer_PROMO_Prestataire-Numerique_FR_{D}_hugo.mp4'))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(WOUT, exist_ok=True)
    w = lambda n, o: json.dump(o, open(os.path.join(here, n), 'w'), ensure_ascii=False, indent=1)
    w(f'example_invest_{DI}.json', INV); w(f'example_invest_{DI}_ZH.json', INV_ZH)
    w(f'example_daily_ACTU_{D}.json', [fix(actu_en, False), fix(actu_fr, True)]); w(f'example_daily_ACTU_{D}_ZH.json', [actu_zh])
    w(f'example_daily_PROMO_{D}.json', [fix(promo_en, False), fix(promo_fr, True)])
    print('ok')
