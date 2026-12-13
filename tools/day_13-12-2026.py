"""Configs of 13/12/2026: actu ARSP decision of 10/12/2026, 213 subcontractors (ALERTE_BIG) and promo ARSP eligibility
before the audit (SOLUTION_COUNT), EN + FR.
python3 day_13-12-2026.py OUTDIR -> writes example_daily_ACTU_13-12-2026.json and example_daily_PROMO_13-12-2026.json
then: python3 make_day13.py example_daily_ACTU_13-12-2026.json ; python3 make_day13.py example_daily_PROMO_13-12-2026.json"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
NB = ' '
def nb(s, fr):
    s = re.sub(r'(\d) (days|jours|DAYS|JOURS|min|M\$|%)', lambda m: m.group(1) + NB + m.group(2), s)
    if fr: s = re.sub(r' ([?:!;%»])', NB + r'\1', s).replace('« ', '«' + NB)
    return s
def fix(o, fr):
    if isinstance(o, str): return nb(o, fr)
    if isinstance(o, list): return [fix(x, fr) for x in o]
    if isinstance(o, dict): return {k: (v if k in ('out', 'music', 'model') else fix(v, fr)) for k, v in o.items()}
    return o
EN = dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice')
FR = dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique')
SRC_EN = 'Sources: Actualite.cd, 11/12/2026 · The Rio Times, 12/12/2026'
SRC_FR = 'Sources : Actualite.cd, 11/12/2026 · The Rio Times, 12/12/2026'

actu_en = dict(EN, model='ALERTE_BIG', hold=1.1, slow=1.0, kicker='DRC · SUBCONTRACTING · ARSP',
  big='213', big_label='SUBCONTRACTORS', head1='213 suppliers lost a mining client this week.', head2='Is yours next?',
  dec_kicker='ARSP · DRC SUBCONTRACTING REGULATOR', dec_date='10/12/2026',
  dec_what='A major copper mine is ordered to end 213 contracts with subcontractors found ineligible.',
  dec_note='No new or renewed contracts with them until they regularise.', src=SRC_EN,
  rule_kicker='THE RULE', rule_words=['Congolese capital', '+', 'DRC head office'],
  rule_note='Unless an exemption applies. Law 17/001, art. 6, as amended on 30/06/2026.',
  clock_title='The corrective plan', clock_mid='30 DAYS', clock_start='Notification', clock_end='Corrective plan',
  clock_note='The notification date is not public.',
  checks_title='If you are a subcontractor', checks=[['Rebuild your eligibility file', 'Capital, head office, registration, any exemption'],
                                                     ['Read your contract', 'Termination clause, notice, invoices still due'],
                                                     ['Get it in writing', 'Don’t count on the inspection truce']],
  cta_pre='Comment', cta_kw='ARSP', cta_line='for a free 15-min call',
  subs=dict(open='213 fournisseurs ont perdu un client minier cette semaine. Et vous ?',
            decision='Le 10/12/2026, l’ARSP ordonne à une grande mine de cuivre de rompre 213 contrats de sous-traitance.',
            rule='La règle : capitaux congolais + siège en RDC, sauf dérogation (loi 17/001, art. 6, modifiée le 30/06/2026).',
            clock='30 jours après notification pour un plan correctif. La date de notification n’est pas publique.',
            checks='Sous-traitant : refaites votre dossier d’éligibilité, relisez votre contrat, faites tout confirmer par écrit.',
            cta='Commentez ARSP pour 15 minutes offertes.'),
  out=os.path.join(OUT, 'SmartLawyer_ARSP-213-Contractors_EN_13-12-2026_hugo.mp4'))
actu_fr = dict(FR, model='ALERTE_BIG', hold=1.1, slow=1.0, kicker='RDC · SOUS-TRAITANCE · ARSP',
  big='213', big_label='SOUS-TRAITANTS', head1='213 fournisseurs ont perdu un client minier cette semaine.', head2='Et vous ?',
  dec_kicker='ARSP · RÉGULATEUR DE LA SOUS-TRAITANCE', dec_date='10/12/2026',
  dec_what='Une grande mine de cuivre doit rompre 213 contrats avec des sous-traitants jugés non éligibles.',
  dec_note='Aucun contrat nouveau ni renouvelé avec eux jusqu’à leur régularisation.', src=SRC_FR,
  rule_kicker='LA RÈGLE', rule_words=['Capitaux congolais', '+', 'Siège en RDC'],
  rule_note='Sauf dérogation. Loi 17/001, art. 6, modifiée le 30/06/2026.',
  clock_title='Le plan correctif', clock_mid='30 JOURS', clock_start='Notification', clock_end='Plan correctif',
  clock_note='La date de notification n’est pas publique.',
  checks_title='Si vous êtes sous-traitant', checks=[['Refaites votre dossier d’éligibilité', 'Capital, siège, enregistrement, dérogation éventuelle'],
                                                     ['Relisez votre contrat', 'Clause de résiliation, préavis, factures encore dues'],
                                                     ['Faites-le confirmer par écrit', 'Ne comptez pas sur la trêve des contrôles']],
  cta_pre='Commentez', cta_kw='ARSP', cta_line='pour 15 minutes offertes',
  out=os.path.join(OUT, 'SmartLawyer_ARSP-213-Sous-Traitants_FR_13-12-2026_hugo.mp4'))

promo_en = dict(EN, model='SOLUTION_COUNT', hold=1.05, slow=1.0,
  top='10/12/2026 · 213 SUBCONTRACTORS', count='30', count_label='DAYS FROM NOTIFICATION',
  pain1='213 subcontractors cut in one decision.', pain2='Is yours next?',
  rule_kicker='ARSP · THE REGULATOR', rule_big='30 days for a corrective plan', rule_text='Given to the mine, counted from notification.', src=SRC_EN,
  steps_title='Before the audit', tab='STEP', steps=[['List your subcontracts', 'Every contract on site, in one register'],
                                                     ['Proof of eligibility', 'For each contractor: capital, head office, registration'],
                                                     ['Fix before the audit', 'Gaps corrected before the regulator asks']],
  stamp='NO FILE =\nNO CONTRACT', stamp_note='What depends on a pending exemption, we mark as open.',
  team_title='Smart Lawyer (legal) + First Business Group (on the ground)',
  team=[['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'Market access · on site\nGovernment relations', 'fbg_logo.png']],
  cta_pre='Comment', cta_kw='ARSP', cta_line='Free 15-min consultation', cta_price='Fees on request',
  out=os.path.join(OUT, 'SmartLawyer_PROMO_ARSP-Eligibility_EN_13-12-2026_hugo.mp4'))
promo_fr = dict(FR, model='SOLUTION_COUNT', hold=1.05, slow=1.0,
  top='10/12/2026 · 213 SOUS-TRAITANTS', count='30', count_label='JOURS APRÈS NOTIFICATION',
  pain1='213 sous-traitants écartés en une décision.', pain2='Le vôtre est-il le prochain ?',
  rule_kicker='ARSP · LE RÉGULATEUR', rule_big='30 jours pour un plan correctif', rule_text='Donnés à la mine, à compter de la notification.', src=SRC_FR,
  steps_title='Avant l’audit', tab='ÉTAPE', steps=[['Lister vos sous-traitances', 'Chaque contrat du site, dans un registre'],
                                                   ['Prouver l’éligibilité', 'Pour chaque prestataire : capital, siège, enregistrement'],
                                                   ['Corriger avant l’audit', 'Les écarts corrigés avant que le régulateur ne demande']],
  stamp='PAS DE DOSSIER =\nPAS DE CONTRAT', stamp_note='Ce qui dépend d’une dérogation en cours, nous le marquons comme ouvert.',
  team_title='Smart Lawyer (juridique) + First Business Group (sur le terrain)',
  team=[['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Accès au marché · terrain\nRelations gouvernementales', 'fbg_logo.png']],
  cta_pre='Commentez', cta_kw='ARSP', cta_line='Consultation gratuite de 15 min', cta_price='Honoraires sur demande',
  out=os.path.join(OUT, 'SmartLawyer_PROMO_ARSP-Eligibilite_FR_13-12-2026_hugo.mp4'))

HERE = os.path.dirname(os.path.abspath(__file__))
json.dump([fix(actu_en, False), fix(actu_fr, True)], open(os.path.join(HERE, 'example_daily_ACTU_13-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
json.dump([fix(promo_en, False), fix(promo_fr, True)], open(os.path.join(HERE, 'example_daily_PROMO_13-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
print('ok')
