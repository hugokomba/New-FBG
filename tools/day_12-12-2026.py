"""Configs of 12/12/2026: actu Congo-Brazzaville digital VAT (ALERTE_ROUTE) and promo DIGITAL / due diligence (SOLUTION_SPLIT), EN + FR.
python3 day_12-12-2026.py OUTDIR -> writes example_daily_ACTU_12-12-2026.json and example_daily_PROMO_12-12-2026.json"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
NB = ' '
def nb(s, fr):
    s = re.sub(r'(\d) (days|jours|min|M\$|%)', lambda m: m.group(1) + NB + m.group(2), s)
    if fr: s = re.sub(r' ([?:!;%»])', NB + r'\1', s).replace('« ', '«' + NB)
    return s
def fix(o, fr):
    if isinstance(o, str): return nb(o, fr)
    if isinstance(o, list): return [fix(x, fr) for x in o]
    if isinstance(o, dict): return {k: (v if k in ('out', 'music', 'model') else fix(v, fr)) for k, v in o.items()}
    return o
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
actu_en = dict(EN, model='ALERTE_ROUTE', hold=1.1, slow=1.0, kicker='CONGO-BRAZZAVILLE · DIGITAL VAT',
  head1='No office in Congo?', head2='18% VAT anyway.', cities=['Washington', 'Paris', 'Dubai'],
  date_pre='Since', date='01/07/2026', date_what='Foreign digital providers with no establishment in Congo must register with the regulator ARPCE.',
  date_note='Registration is on the ARPCE digital VAT portal.', src='Sources: KPMG, 30/10/2026 · Fonoa, 29/06/2026',
  facts_title='The rule', facts=[['18% VAT', 'Charged on your digital sales into Congo'], ['No threshold', 'From the first sale, whatever your turnover'],
                                 ['Quarterly returns', 'Filed on the ARPCE portal']],
  scope='Software · apps · platforms · online services',
  checks_title='What we check, in order', checks=[['Are you in scope?', 'What you sell, and to whom, in Congo'],
                                                  ['Register before you invoice', 'On the ARPCE portal, before the first invoice'],
                                                  ['Keep proof of location', 'Billing address, payment, IP: your file if questions come']],
  order_kicker='THE ENTRY ORDER', order=['Scope', 'Register', 'Invoice'], order_note='Still open: penalties are not published.',
  cta_pre='Comment', cta_kw='CONGO', cta_line='and get the scope checklist',
  subs=dict(open='Pas de bureau au Congo ? TVA de 18 % quand même.',
            date='Depuis le 01/07/2026, les prestataires numériques étrangers sans établissement au Congo s’enregistrent auprès de l’ARPCE.',
            facts='TVA de 18 %, aucun seuil, déclarations trimestrielles : logiciels, applis, plateformes, services en ligne.',
            checks='Dans l’ordre : êtes-vous concerné ? enregistrement avant la 1re facture ; preuve de la localisation du client.',
            order='Champ, enregistrement, facture. Encore inconnu : les pénalités, non publiées.',
            cta='Commentez CONGO pour recevoir la checklist.'),
  out=os.path.join(OUT, 'SmartLawyer_Congo-Digital-VAT_EN_12-12-2026_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_ROUTE', hold=1.1, slow=1.0, kicker='CONGO-BRAZZAVILLE · TVA NUMÉRIQUE',
  head1='Pas de bureau au Congo ?', head2='TVA de 18 % quand même.', cities=['Washington', 'Paris', 'Dubaï'],
  date_pre='Depuis le', date='01/07/2026', date_what='Les prestataires numériques étrangers sans établissement au Congo doivent s’enregistrer auprès de l’ARPCE.',
  date_note='L’enregistrement se fait sur le portail TVA numérique de l’ARPCE.', src='Sources : KPMG, 30/10/2026 · Fonoa, 29/06/2026',
  facts_title='La règle', facts=[['TVA de 18 %', 'Sur vos ventes numériques au Congo'], ['Aucun seuil', 'Dès la première vente, quel que soit le chiffre d’affaires'],
                                 ['Déclarations trimestrielles', 'Sur le portail de l’ARPCE']],
  scope='Logiciels · applis · plateformes · services en ligne',
  checks_title='Ce que nous vérifions, dans l’ordre', checks=[['Êtes-vous concerné ?', 'Ce que vous vendez, et à qui, au Congo'],
                                                              ['S’enregistrer avant de facturer', 'Sur le portail de l’ARPCE, avant la 1re facture'],
                                                              ['Garder la preuve de localisation', 'Adresse, paiement, IP : votre dossier en cas de questions']],
  order_kicker='L’ORDRE D’ENTRÉE', order=['Champ', 'Enregistrement', 'Facture'], order_note='Encore inconnu : les pénalités, non publiées.',
  cta_pre='Commentez', cta_kw='CONGO', cta_line='et recevez la checklist',
  out=os.path.join(OUT, 'SmartLawyer_Congo-TVA-Numerique_FR_12-12-2026_hugo.mp4'))
promo_en = dict(EN, model='SOLUTION_SPLIT', hold=1.05, slow=1.0,
  top_label='THE INVESTOR ASKED FOR', pain1='Your licences.', asked=['Registration', 'Licences', 'Contracts'],
  bot_label='YOU SENT', pain2='A logo.',
  scan_title='Due diligence starts with your file.', scan_note='Before investing, a serious investor checks it line by line.',
  steps_title='What we check first', tab='CHECK', steps=[['Company registered', 'Your RCCM registration is clean'],
                                                          ['Sector authorisation', 'ARPTC, if your activity needs it'],
                                                          ['Contracts and IP in order', 'Contracts, brand and code belong to the company']],
  ready='Ready\nbefore they ask.', ready_note='We prepare the file, and we mark what remains open.',
  team_title='Smart Lawyer (legal) + First Business Group (on the ground)',
  team=[['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'On the ground', 'fbg_logo.png']],
  cta_pre='Comment', cta_kw='DIGITAL', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, 'SmartLawyer_PROMO_Digital-Due-Diligence_EN_12-12-2026_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_SPLIT', hold=1.05, slow=1.0,
  top_label='L’INVESTISSEUR A DEMANDÉ', pain1='Vos autorisations.', asked=['Immatriculation', 'Autorisations', 'Contrats'],
  bot_label='VOUS AVEZ ENVOYÉ', pain2='Un logo.',
  scan_title='La due diligence commence par votre dossier.', scan_note='Avant d’investir, un investisseur sérieux le vérifie ligne par ligne.',
  steps_title='Ce que nous vérifions d’abord', tab='POINT', steps=[['Société immatriculée', 'Votre immatriculation au RCCM est propre'],
                                                                    ['Autorisation sectorielle', 'ARPTC, si votre activité l’exige'],
                                                                    ['Contrats et propriété intellectuelle', 'Contrats, marque et code appartiennent à la société']],
  ready='Prêt avant\nqu’ils demandent.', ready_note='Nous préparons le dossier et indiquons ce qui reste ouvert.',
  team_title='Smart Lawyer (juridique) + First Business Group (sur le terrain)',
  team=[['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Sur le terrain', 'fbg_logo.png']],
  cta_pre='Commentez', cta_kw='DIGITAL', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, 'SmartLawyer_PROMO_Numerique-Due-Diligence_FR_12-12-2026_hugo.mp4'))
HERE = os.path.dirname(os.path.abspath(__file__))
json.dump([fix(actu_en, False), fix(actu_fr, True)], open(os.path.join(HERE, 'example_daily_ACTU_12-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
json.dump([fix(promo_en, False), fix(promo_fr, True)], open(os.path.join(HERE, 'example_daily_PROMO_12-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
print('ok')
