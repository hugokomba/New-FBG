"""Configs of 08/12/2026: actu ARSP (ALERTE_MYTH) and promo BCC payment licence (SOLUTION_SCENE), EN + FR.
python3 day_08-12-2026.py OUTDIR -> writes example_daily_ACTU_08-12-2026.json and example_daily_PROMO_08-12-2026.json"""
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
SRC = 'ARSP, decision 41/ARSP/DG/2026 · Actualite.cd, 05/12/2026 · 7sur7.cd, 06/12/2026'
SRCF = 'ARSP, décision n° 41/ARSP/DG/2026 · Actualite.cd, 05/12/2026 · 7sur7.cd, 06/12/2026'
actu_en = dict(EN, model='ALERTE_MYTH', hold=1.1, slow=1.0, kicker='DRC · SUBCONTRACTING · ARSP',
  myth_chip='MYTH', myth='A non-compliant subcontractor is only the subcontractor’s problem.',
  real_chip='REALITY', reality='The regulator ordered the client to end 21 contracts.',
  dec_ref='ARSP DECISION 41/ARSP/DG/2026', dec_date='04/12/2026', big='21', big_label='SUBCONTRACTORS RULED INELIGIBLE',
  big_note='At a major copper-cobalt miner in Lualaba. Supplier lists 2023 to 2025 reviewed.', dec_src='Sources: ' + SRC,
  order_title='The order', order=['End the contracts', 'Award nothing new until they regularise', 'Remove them from the supplier list',
                                  'File a corrective plan within 30 days of notification'], order_src='Sources: ' + SRC,
  checks_title='3 checks before you sign', checks=[['ARSP eligibility, today', 'On the day you sign, not last year'],
                                                     ['Who owns it', 'Its shareholders and where it is registered'],
                                                     ['A clean exit clause', 'The contract ends cleanly, the work goes on']],
  unk_kicker='STILL OPEN', unk='Notification date: not published', unk_line='Your contract should already plan the exit.',
  cta_pre='Comment', cta_kw='ARSP', cta_line='and get the 3-point checklist',
  subs=dict(open='Mythe : un sous-traitant non conforme ne concerne que lui. Réalité : le régulateur a ordonné au client de rompre 21 contrats.',
            dec='Décision ARSP du 04/12/2026 : 21 sous-traitants jugés non éligibles chez un grand minier du Lualaba.',
            order='Résilier, ne plus rien attribuer, retirer du fichier, plan correctif dans les 30 jours suivant la notification.',
            checks='3 vérifications avant de signer : éligibilité ARSP le jour J, actionnariat, clause de sortie nette.',
            unk='Date de notification non publiée : votre contrat doit déjà prévoir la sortie.',
            cta='Commentez ARSP pour recevoir la checklist en 3 points.'),
  out=os.path.join(OUT, 'SmartLawyer_ARSP-Contractors_EN_08-12-2026_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_MYTH', hold=1.1, slow=1.0, kicker='RDC · SOUS-TRAITANCE · ARSP',
  myth_chip='MYTHE', myth='Un sous-traitant non conforme, c’est le problème du sous-traitant.',
  real_chip='RÉALITÉ', reality='Le régulateur a ordonné au client de rompre 21 contrats.',
  dec_ref='DÉCISION ARSP N° 41/ARSP/DG/2026', dec_date='04/12/2026', big='21', big_label='SOUS-TRAITANTS JUGÉS NON ÉLIGIBLES',
  big_note='Chez un grand minier du cuivre et du cobalt, au Lualaba. Listes de fournisseurs 2023 à 2025 contrôlées.', dec_src='Sources : ' + SRCF,
  order_title='L’ordre', order=['Résilier les contrats', 'Ne plus rien attribuer jusqu’à régularisation', 'Les retirer du fichier des fournisseurs',
                                'Plan correctif dans les 30 jours suivant la notification'], order_src='Sources : ' + SRCF,
  checks_title='3 vérifications avant de signer', checks=[['Éligibilité ARSP, aujourd’hui', 'Le jour de la signature, pas l’an dernier'],
                                                           ['Qui le détient', 'Ses actionnaires et son lieu d’immatriculation'],
                                                           ['Une clause de sortie nette', 'Le contrat prend fin proprement, le travail continue']],
  unk_kicker='ENCORE INCONNU', unk='Date de notification : non\u00a0publiée', unk_line='Votre contrat doit déjà prévoir la sortie.',
  cta_pre='Commentez', cta_kw='ARSP', cta_line='et recevez la checklist en 3 points',
  out=os.path.join(OUT, 'SmartLawyer_ARSP-Sous-Traitants_FR_08-12-2026_hugo.mp4'))
promo_en = dict(EN, model='SOLUTION_SCENE', hold=1.05, slow=1.0,
  scene_time='Monday, 9 a.m.', scene_what='Launch day for your payment app.', phone_btn='PAY',
  pain1='Your app is ready.', pain2='Your licence isn’t.',
  tiles=['PAYMENT?', 'E-MONEY?', 'TRANSFER?'], tiles_line='In the DRC, the Central Bank licenses each activity separately.',
  steps_title='How we secure it', steps=[['Your exact activity', 'What your app really does with money, in writing'],
                                         ['The right BCC category', 'Matched to that activity before anything is filed'],
                                         ['A complete file', 'Built in full and followed with the Central Bank']],
  warn_head='ONE MISTAKE TO AVOID', warn_big='Wrong category = start again', warn_note='So the category is settled first.',
  team_title='Smart Lawyer (legal) + First Business Group (on the ground)',
  team=[['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'On the ground', 'fbg_logo.png']],
  cta_pre='Comment', cta_kw='BCC', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, 'SmartLawyer_PROMO_Payment-Licence_EN_08-12-2026_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_SCENE', hold=1.05, slow=1.0,
  scene_time='Lundi, 9 h', scene_what='Jour du lancement de votre appli de paiement.', phone_btn='PAYER',
  pain1='Votre application est prête.', pain2='Votre agrément, non.',
  tiles=['PAIEMENT ?', 'MONNAIE ÉLECTRONIQUE ?', 'TRANSFERT ?'], tiles_line='En RDC, la Banque centrale agrée chaque activité séparément.',
  steps_title='Comment nous sécurisons', steps=[['Votre activité exacte', 'Ce que votre appli fait vraiment avec l’argent, par écrit'],
                                                ['La bonne catégorie BCC', 'Rattachée à cette activité avant tout dépôt'],
                                                ['Un dossier complet', 'Monté en entier et suivi auprès de la Banque centrale']],
  warn_head='UNE ERREUR À ÉVITER', warn_big='Mauvaise catégorie = tout recommencer', warn_note='La catégorie se règle donc en premier.',
  team_title='Smart Lawyer (juridique) + First Business Group (sur le terrain)',
  team=[['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Sur le terrain', 'fbg_logo.png']],
  cta_pre='Commentez', cta_kw='BCC', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, 'SmartLawyer_PROMO_Agrement-Paiement_FR_08-12-2026_hugo.mp4'))
HERE = os.path.dirname(os.path.abspath(__file__))
json.dump([fix(actu_en, False), fix(actu_fr, True)], open(os.path.join(HERE, 'example_daily_ACTU_08-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
json.dump([fix(promo_en, False), fix(promo_fr, True)], open(os.path.join(HERE, 'example_daily_PROMO_08-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
print('ok')
