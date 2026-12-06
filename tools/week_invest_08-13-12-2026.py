"""Builds the configs of the 12 investor videos of 08/12 -> 13/12/2026 (EN + FR) from the Stratege's scripts.
python3 week_invest_08-13-12-2026.py OUTDIR  -> writes example_invest_DD-12-2026.json (one per publication day)"""
import json, sys, os, re
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
G, I, S = [201, 162, 39], [247, 244, 236], [178, 186, 200]
NB = ' '
COMMON = {
 'EN': dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice',
            core='We know the roadblocks before you hit them, and we clear them.', core_gold=['roadblocks', 'clear'],
            cta_pre='Talk to us before you commit:', cta_main='Book a free 15 min call', cta_alt='or DM us',
            gain_title='WHAT YOU GAIN', myth_chip='MYTH', real_chip='REALITY', of=' of ',
            team=[['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'On the ground', 'fbg_logo.png']]),
 'FR': dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique',
            core='Nous connaissons les blocages avant que vous les rencontriez, et nous les neutralisons.', core_gold=['blocages', 'neutralisons'],
            cta_pre='Parlez-nous avant de vous engager :', cta_main='Réservez un appel gratuit de 15 min', cta_alt='ou écrivez-nous',
            gain_title='CE QUE VOUS GAGNEZ', myth_chip='MYTHE', real_chip='RÉALITÉ', of=' sur ',
            team=[['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Sur le terrain', 'fbg_logo.png']]),
}

def nb(s, fr):
    s = s.replace('15 min', '15' + NB + 'min')
    if fr:
        s = re.sub(r' ([?:!;%»])', NB + r'\1', s); s = s.replace('« ', '«' + NB)
    return s
def fix(o, fr):
    if isinstance(o, str): return nb(o, fr)
    if isinstance(o, list): return [fix(x, fr) for x in o]
    if isinstance(o, dict): return {k: (v if k in ('out', 'music', 'bg', 'model') else fix(v, fr)) for k, v in o.items()}
    return o

DAYS = {}
def V(day, subj, bg, scenes, en, fr, hold=1.2):
    for lang, d, sj in (('EN', en, subj[0]), ('FR', fr, subj[1])):
        c = dict(COMMON[lang]); c.update(d); c.update(bg=bg, scenes=scenes, hold=hold, slow=1.15)
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{sj}_{lang}_{day}-12-2026_hugo.mp4')
        DAYS.setdefault(day, []).append(fix(c, lang == 'FR'))

GAIN3_EN = ['Full visibility', 'Informed decisions', 'No surprise later']
GAIN3_FR = ['Une visibilité complète', 'Des décisions éclairées', 'Aucune surprise ensuite']

# ===================== Tue 08/12 · UAE + Qatar =====================
V('08', ('How-Fast', 'Quelle-Vitesse'), 'dots',
  [['myth_open', 4.6], ['ctx_big', 4.4], ['steps_cards', 8.4], ['gain_pills', 3.8], ['core_zoom', 3.4], ['cta', 4.6]],
  dict(tag='DRC · OUR APPROACH', myth='Speed in the DRC comes from a promised date.',
       reality='Speed is a sequence: the right steps, in the right order.', myth_src='How fast can you move in the DRC? Our honest answer.',
       tgt_kicker='OHADA BUSINESS LAW', tgt_big='17', tgt_text='states share the same company law, the DRC included.',
       tgt_note='The rules are written. What takes time is the order you follow them in.',
       tgt_src='Sources: OHADA.com, member states · Wikipedia, OHADA',
       steps_title='How we work', steps_sub='Our honest answer to “how fast?”',
       steps=[['Map every approval', 'Everything your project needs, in the right order'],
              ['File ready before the meeting', 'Each file built before the first appointment'],
              ['The right desk, named', 'We identify the office that decides and follow up on the ground']],
       gain_line='No deadline promised. No surprise.', gain=['The full map, in writing', 'Certain vs pending, clear', 'No dead time between steps']),
  dict(tag='RDC · NOTRE APPROCHE', myth='En RDC, la vitesse vient d’une date promise.',
       reality='La vitesse est une séquence : les bonnes étapes, dans le bon ordre.', myth_src='À quelle vitesse avancer en RDC ? Notre réponse honnête.',
       tgt_kicker='DROIT DES AFFAIRES OHADA', tgt_big='17', tgt_text='États partagent le même droit des sociétés, dont la RDC.',
       tgt_note='Les règles sont écrites. Ce qui prend du temps, c’est l’ordre dans lequel on les suit.',
       tgt_src='Sources : OHADA.com, États membres · Wikipédia, OHADA',
       steps_title='Notre méthode', steps_sub='Notre réponse honnête à « en combien de temps ? »',
       steps=[['Carte des autorisations', 'Tout ce que votre projet exige, dans le bon ordre'],
              ['Dossier prêt avant le rendez-vous', 'Chaque dossier monté avant le premier rendez-vous'],
              ['Le bon guichet, nommé', 'Nous identifions le service qui décide et suivons sur le terrain']],
       gain_line='Aucun délai promis. Aucune surprise.', gain=['La carte complète, par écrit', 'Le sûr et l’incertain, séparés', 'Aucun temps mort']))

V('08', ('UAE-CEPA', 'CEPA-Emirats'), 'grad',
  [['split_open', 4.8], ['ctx_card', 5.0], ['steps_list', 8.6], ['gain_icons', 3.8], ['core_lines', 3.4], ['cta', 4.6]],
  dict(tag='DRC · UAE TRADE', top_chip='TARIFFS', top='Since 30/10/2026: removed on most product lines.',
       top_note='The UAE–DRC CEPA is now in force.', bot_chip='STILL NEEDED', bot='Your Congolese entity and licences.',
       bot_note='The agreement does not grant them.',
       date='30 Oct 2026', date_what='The UAE–DRC CEPA enters into force', ctx1='Tariffs removed on the vast majority of product lines.',
       ctx2='Lower tariffs. Same local paperwork.', ctx_src='Sources: Khaleej Times, 30/10/2026 · Gulf Today, 30/10/2026',
       steps_title='What we check',
       steps=[['Your product line', 'Your exact line in the published schedule'], ['Origin proof', 'How origin must be proven at the border'],
              ['Local licences', 'The Congolese entity and licences you still need']],
       gain=['Confirmed', 'Still open', 'No surprise'], gain_line='A clear note: what the agreement gives you, and what it does not.'),
  dict(tag='RDC · COMMERCE ÉMIRATS', top_chip='DROITS DE DOUANE', top='Depuis le 30/10/2026 : supprimés sur la plupart des lignes.',
       top_note='Le CEPA Émirats-RDC est désormais en vigueur.', bot_chip='TOUJOURS NÉCESSAIRES', bot='Votre société et vos licences congolaises.',
       bot_note='L’accord ne les accorde pas.',
       date='30 oct. 2026', date_what='Entrée en vigueur du CEPA Émirats-RDC', ctx1='Droits supprimés sur la grande majorité des lignes tarifaires.',
       ctx2='Moins de droits. Mêmes formalités locales.', ctx_src='Sources : Khaleej Times, 30/10/2026 · Gulf Today, 30/10/2026',
       steps_title='Ce que nous vérifions',
       steps=[['Votre ligne tarifaire', 'Votre ligne exacte dans la liste publiée'], ['La preuve d’origine', 'Comment prouver l’origine à la frontière'],
              ['Les licences locales', 'La société et les licences congolaises encore nécessaires']],
       gain=['Confirmé', 'Encore ouvert', 'Aucune surprise'], gain_line='Une note claire : ce que l’accord vous donne, et ce qu’il ne donne pas.'), hold=1.18)

# ===================== Wed 09/12 · France, Netherlands, Italy =====================
V('09', ('Two-Sources', 'Deux-Sources'), 'arcs',
  [['scene_open', 4.6], ['ctx_cards', 4.4], ['step1', 2.6], ['step2', 2.6], ['step3', 2.8], ['gain_center', 3.6], ['core_fade', 3.6], ['cta', 4.6]],
  dict(tag='DRC · OUR METHOD', scene=[['This week.', G, 'Bold', 54], ['We removed a date from our own video.', I, 'Black', 88],
                                      ['It had only one open source.', S, 'ExtraBold', 60]],
       scene_first=2, scene_icon='strike', strike_text='DEADLINE · ONE SOURCE', scene_src='The question: is that DRC deadline real?',
       cost_title='WHAT HELD, WHAT DID NOT', costs=['Rule: 10% Congolese ownership', 'Confirmed: 2018 Mining Code, art. 71 bis', 'Reported date: one source, so removed'],
       cost_src='Sources: Chambers, 25/01/2024 · Mining Weekly, 22/07/2026',
       steps_title='OUR METHOD', steps=[['Official text first', 'We read the law itself before any article'],
                                        ['Two dated sources', 'Every date or figure needs two open, dated sources'],
                                        ['Certain · announced · unknown', 'Each point sorted and written down']],
       gain_line='Decisions on facts, not on noise.', gain=['Facts that hold', 'What is still open', 'No surprise later']),
  dict(tag='RDC · NOTRE MÉTHODE', scene=[['Cette semaine.', G, 'Bold', 54], ['Nous avons retiré une date de notre propre vidéo.', I, 'Black', 84],
                                         ['Elle n’avait qu’une source ouverte.', S, 'ExtraBold', 60]],
       scene_first=2, scene_icon='strike', strike_text='ÉCHÉANCE · UNE SOURCE', scene_src='La question : cette échéance en RDC est-elle réelle ?',
       cost_title='CE QUI TIENT, CE QUI NE TIENT PAS', costs=['Règle : 10 % de Congolais au capital', 'Confirmée : Code minier 2018, art. 71 bis', 'Date annoncée : une source, donc retirée'],
       cost_src='Sources : Chambers, 25/01/2024 · Mining Weekly, 22/07/2026',
       steps_title='NOTRE MÉTHODE', steps=[['Le texte officiel d’abord', 'Nous lisons la loi elle-même avant tout article'],
                                           ['Deux sources datées', 'Chaque date ou chiffre exige deux sources ouvertes et datées'],
                                           ['Sûr · annoncé · inconnu', 'Chaque point classé et écrit']],
       gain_line='Des décisions sur des faits, pas sur du bruit.', gain=['Des faits solides', 'Ce qui reste ouvert', 'Aucune surprise ensuite']), hold=1.22)

V('09', ('Angola-Visa', 'Angola-Visa'), 'tri',
  [['q_open', 4.0], ['ctx_card', 5.2], ['steps_frise', 8.6], ['gain_icons', 3.8], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='ANGOLA · WITH JLF ADVOGADOS', q='Engineers to Angola on a tourist visa?', q_sub='Check this first.',
       date='March 2026', date_what='Two circulars: 01/03 and 16/03/2026', ctx1='No work or service delivery on a tourist visa.',
       ctx2='Closer checks in oil, gas and offshore.', ctx_src='Sources: EY, 15/04/2026 · Fragomen, 04/05/2026',
       steps_title='How we work', steps=[['What the mission really is', 'What each person will actually do on site'],
                                         ['The matching visa', 'With JLF Advogados in Luanda: the right visa and permit'],
                                         ['The contract chain', 'Who carries that obligation in your subcontract']],
       gain=['Right papers', 'Questions settled early', 'No surprise'], gain_line='You plan mobilisation on documents that match the work.'),
  dict(tag='ANGOLA · AVEC JLF ADVOGADOS', q='Des ingénieurs en Angola avec un visa touristique ?', q_sub='Vérifiez d’abord ceci.',
       date='Mars 2026', date_what='Deux circulaires : 01/03 et 16/03/2026', ctx1='Pas de travail ni de prestation sous visa touristique.',
       ctx2='Contrôles renforcés dans le pétrole, le gaz et l’offshore.', ctx_src='Sources : EY, 15/04/2026 · Fragomen, 04/05/2026',
       steps_title='Notre méthode', steps=[['La nature réelle de la mission', 'Ce que chaque personne fera réellement sur site'],
                                           ['Le visa correspondant', 'Avec JLF Advogados à Luanda : le bon visa et le bon permis'],
                                           ['La chaîne contractuelle', 'Qui porte cette obligation dans votre sous-traitance']],
       gain=['Les bons papiers', 'Questions réglées tôt', 'Aucune surprise'], gain_line='Vous planifiez la mobilisation sur des documents conformes au travail.'))

# ===================== Thu 10/12 · United States =====================
V('10', ('Washington-Accords', 'Accords-Washington'), 'lines',
  [['map_open', 4.4], ['ctx_cards', 4.8], ['steps_outline', 8.6], ['gain_pills', 3.8], ['core_lines', 3.4], ['cta', 4.6]],
  dict(tag='DRC · CRITICAL MINERALS', pins=['Washington', 'Kinshasa'], q='A US company entering the DRC?',
       q_sub='After the Washington Accords: three things first.',
       cost_title='THREE LEGAL FACTS', costs=['04/12/2025: US–DRC partnership on critical minerals', 'FCPA: DOJ guidelines of 09/06/2025', 'US–DRC investment treaty, in force since 1989'],
       cost_src='Sources: Washington Times · S&P Global · Skadden · Harvard Law Forum · USTR · UNCTAD',
       steps_title='What we check', steps=[['FCPA: every third party', 'Agents and partners screened before engagement'],
                                           ['Treaty: the right structure', 'A holding structured to keep the treaty’s protection'],
                                           ['Local titles: at the registry', 'Titles and entities verified before money moves']],
       gain_line='A written map: confirmed, announced, open.', gain=GAIN3_EN),
  dict(tag='RDC · MINERAIS CRITIQUES', pins=['Washington', 'Kinshasa'], q='Entreprise américaine, cap sur la RDC ?',
       q_sub='Après les Accords de Washington : trois points d’abord.',
       cost_title='TROIS FAITS JURIDIQUES', costs=['04/12/2025 : partenariat États-Unis–RDC, minerais critiques', 'FCPA : lignes directrices du DOJ du 09/06/2025', 'Traité d’investissement États-Unis–RDC, en vigueur depuis 1989'],
       cost_src='Sources : Washington Times · S&P Global · Skadden · Harvard Law Forum · USTR · CNUCED',
       steps_title='Ce que nous vérifions', steps=[['FCPA : chaque tiers', 'Agents et partenaires vérifiés avant l’engagement'],
                                                   ['Traité : la bonne structure', 'Une détention structurée pour garder la protection du traité'],
                                                   ['Titres locaux : au registre', 'Titres et sociétés vérifiés avant tout transfert']],
       gain_line='Une carte écrite : confirmé, annoncé, ouvert.', gain=GAIN3_FR))

V('10', ('Subcontracting-Orders', 'Sous-Traitance'), 'grad',
  [['law_open', 4.8], ['ctx_cards', 4.6], ['steps_cards', 8.4], ['gain_center', 3.6], ['core_zoom', 3.4], ['cta', 4.6]],
  dict(tag='DRC · MINING', hook='Can a DRC regulator end your subcontracts?',
       doc_head='LAW 17/001 · ART. 6 (AMENDED 30/06/2026) · SUMMARY',
       doc_lines=[['Subcontracting is reserved to companies', False], ['with Congolese capital', True], ['and a head office in the DRC.', True]],
       law_src='Sources: ACP, 11/11/2026 · actualite.cd, 29/11/2026',
       cost_title='IN NOVEMBER 2026', costs=['Orders of 10/11 and 27/11/2026', 'Miners told to end ineligible subcontracts', 'A corrective plan within 30 days'],
       cost_src='Sources: ACP, 11/11/2026 · actualite.cd, 29/11/2026',
       steps_title='How we work', steps_sub='Before the regulator asks',
       steps=[['List every subcontract', 'Every contract on your site, in one register'], ['Check each one’s eligibility', 'Capital, head office and registration'],
              ['Fix before the audit', 'Replacement or regularisation, planned']],
       gain_line='No surprise order.', gain=['A clean file for lenders', 'Informed decisions', 'Operations keep running']),
  dict(tag='RDC · MINES', hook='Un régulateur en RDC peut-il rompre vos sous-traitances ?',
       doc_head='LOI 17/001 · ART. 6 (MODIFIÉE LE 30/06/2026) · RÉSUMÉ',
       doc_lines=[['La sous-traitance est réservée aux sociétés', False], ['à capitaux congolais', True], ['ayant leur siège en RDC.', True]],
       law_src='Sources : ACP, 11/11/2026 · actualite.cd, 29/11/2026',
       cost_title='EN NOVEMBRE 2026', costs=['Décisions des 10/11 et 27/11/2026', 'Des miniers sommés de rompre avec des sous-traitants non éligibles', 'Un plan correctif sous 30 jours'],
       cost_src='Sources : ACP, 11/11/2026 · actualite.cd, 29/11/2026',
       steps_title='Notre méthode', steps_sub='Avant que le régulateur ne le demande',
       steps=[['Lister chaque sous-traitance', 'Chaque contrat du site, dans un registre'], ['Vérifier l’éligibilité', 'Capital, siège et enregistrement de chacun'],
              ['Corriger avant l’audit', 'Remplacement ou régularisation, planifiés']],
       gain_line='Aucune décision surprise.', gain=['Un dossier propre', 'Des décisions éclairées', 'L’activité continue']))

# ===================== Fri 11/12 · UAE + Qatar =====================
V('11', ('Legal-and-Ground', 'Juridique-Terrain'), 'tri',
  [['myth_open', 4.6], ['ctx_list', 4.4], ['steps_list', 8.6], ['gain_icons', 3.8], ['core_fade', 3.6], ['cta', 4.6]],
  dict(tag='DRC · MINING EXPORTS', myth='A good legal file is enough in Kinshasa.', reality='Legal and on the ground, together, in one file.',
       myth_src='Why do some DRC files move and others wait?',
       cost_title='One example', costs=['Concentrate export ban: 29/06/2026', 'One-year waivers, by the Minister of Mines', 'Criteria: not published'],
       cost_src='Sources: TimesLive/Reuters, 06/08/2026 · Ecomatin, 07/08/2026',
       steps_title='How we work', steps=[['Legal: who may apply', 'Smart Lawyer checks if you are eligible'],
                                         ['Legal: a reasoned file', 'A complete file, built before filing'],
                                         ['Ground: the right office', 'First Business Group files it and follows it, step by step']],
       gain=['One team', 'Questions answered early', 'No hand-off gaps'], gain_line='No outcome promised. No step forgotten.'),
  dict(tag='RDC · EXPORTS MINIERS', myth='À Kinshasa, un bon dossier juridique suffit.', reality='Le juridique et le terrain, ensemble, dans un seul dossier.',
       myth_src='Pourquoi certains dossiers avancent en RDC et d’autres attendent ?',
       cost_title='Un exemple', costs=['Export des concentrés interdit : 29/06/2026', 'Dérogations d’un an, par le ministre des Mines', 'Critères : non publiés'],
       cost_src='Sources : TimesLive/Reuters, 06/08/2026 · Ecomatin, 07/08/2026',
       steps_title='Notre méthode', steps=[['Juridique : qui peut demander', 'Smart Lawyer vérifie votre éligibilité'],
                                           ['Juridique : un dossier motivé', 'Un dossier complet, monté avant le dépôt'],
                                           ['Terrain : le bon service', 'First Business Group le dépose et le suit, étape par étape']],
       gain=['Une équipe', 'Questions anticipées', 'Aucun temps mort'], gain_line='Aucun résultat promis. Aucune étape oubliée.'))

V('11', ('Cobalt-Halt', 'Cobalt-Suspension'), 'arcs',
  [['dl_open', 4.8], ['ctx_cards', 4.4], ['steps_frise', 8.6], ['gain_pills', 3.8], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='DRC · COBALT', dl_kicker='DRC COBALT EXPORTS · SUSPENDED', dl_big='4', dl_unit='MONTHS',
       dl_text='Until further notice. A review is planned four months after entry into force.',
       today_frac=0.09, tl_start='30/11/2026', tl_end='Review', tl_today='Today', dl_src='Sources: Investing News · Le360 Afrique, 24/11/2026',
       cost_title='CERTAIN · OPEN', costs=['Certain: the suspension, since 30/11/2026', 'Open: what happens to quotas', 'Next: the review, four months on'],
       cost_src='Sources: Investing News, 24/11/2026 · Le360 Afrique, 24/11/2026',
       steps_title='What we check', steps=[['Volumes and stock', 'Contracted, shipped and in stock'],
                                           ['Force majeure clause', 'Force majeure and change-in-law, read against the decision'],
                                           ['Financing covenants', 'What your lenders and trade financiers must be told']],
       gain_line='What is certain. What is open. The date to watch.', gain=GAIN3_EN),
  dict(tag='RDC · COBALT', dl_kicker='EXPORTS DE COBALT RDC · SUSPENDUS', dl_big='4', dl_unit='MOIS',
       dl_text='Jusqu’à nouvel ordre. Une revue est prévue quatre mois après l’entrée en vigueur.',
       today_frac=0.09, tl_start='30/11/2026', tl_end='Revue', tl_today='Aujourd’hui', dl_src='Sources : Investing News · Le360 Afrique, 24/11/2026',
       cost_title='SÛR · OUVERT', costs=['Sûr : la suspension, depuis le 30/11/2026', 'Ouvert : le sort des quotas', 'Ensuite : la revue, quatre mois après'],
       cost_src='Sources : Investing News, 24/11/2026 · Le360 Afrique, 24/11/2026',
       steps_title='Ce que nous vérifions', steps=[['Volumes et stocks', 'Contractés, expédiés et en stock'],
                                                   ['Clause de force majeure', 'Force majeure et changement de loi, lus au regard de la décision'],
                                                   ['Engagements de financement', 'Ce qui doit être notifié à vos prêteurs et financeurs']],
       gain_line='Ce qui est sûr. Ce qui reste ouvert. La date à surveiller.', gain=GAIN3_FR))

# ===================== Sat 12/12 · France, Netherlands, Italy =====================
V('12', ('Lobito-Corridor', 'Corridor-Lobito'), 'lines',
  [['split_open', 4.8], ['ctx_card', 5.0], ['step1', 2.6], ['step2', 2.6], ['step3', 2.8], ['gain_center', 3.6], ['core_zoom', 3.4], ['cta', 4.6]],
  dict(tag='DRC–ANGOLA · LOBITO', top_chip='KOLWEZI · DRC', top='OHADA law. Concentrate exports banned since 29/06/2026.',
       top_note='Copper and cobalt concentrates.', bot_chip='LOBITO · ANGOLA', bot='Not an OHADA state: its own law.',
       bot_note='Kolwezi to Lobito: who checks the rules on both sides?',
       date='29 Jun 2026', date_what='The DRC bans copper and cobalt concentrate exports', ctx1='What leaves one side must fit the other.',
       ctx2='One corridor. Two legal systems. One file.', ctx_src='Sources: TimesLive/Reuters · Ecomatin · OHADA.com · Wikipedia',
       steps_title='HOW WE WORK', steps=[['DRC side: what may leave', 'In Kinshasa, what your product may legally export'],
                                         ['Angola side: with JLF Advogados', 'In Luanda: entity, permits and contracts'],
                                         ['One file, one sequence', 'Nothing waits at the border for a missing paper']],
       gain_line='One team. Two countries. No gap.', gain=['Full visibility', 'Informed decisions', 'No surprise later']),
  dict(tag='RDC–ANGOLA · LOBITO', top_chip='KOLWEZI · RDC', top='Droit OHADA. Export des concentrés interdit depuis le 29/06/2026.',
       top_note='Concentrés de cuivre et de cobalt.', bot_chip='LOBITO · ANGOLA', bot='Hors OHADA : son propre droit.',
       bot_note='De Kolwezi à Lobito : qui vérifie les règles des deux côtés ?',
       date='29 juin 2026', date_what='La RDC interdit l’export des concentrés de cuivre et de cobalt', ctx1='Ce qui part d’un côté doit être conforme de l’autre.',
       ctx2='Un corridor. Deux systèmes juridiques. Un seul dossier.', ctx_src='Sources : TimesLive/Reuters · Ecomatin · OHADA.com · Wikipédia',
       steps_title='NOTRE MÉTHODE', steps=[['Côté RDC : ce qui peut sortir', 'À Kinshasa, ce que votre produit peut légalement exporter'],
                                           ['Côté Angola : avec JLF Advogados', 'À Luanda : société, permis et contrats'],
                                           ['Un dossier, une séquence', 'Rien n’attend à la frontière faute d’un papier']],
       gain_line='Une équipe. Deux pays. Aucun trou.', gain=['Une visibilité complète', 'Des décisions éclairées', 'Aucune surprise ensuite']), hold=1.2)

V('12', ('Angola-Not-OHADA', 'Angola-Hors-OHADA'), 'dots',
  [['big_open', 4.2], ['ctx_list', 4.4], ['steps_cards', 8.4], ['gain_icons', 3.8], ['core_lines', 3.4], ['cta', 4.6]],
  dict(tag='ANGOLA · STRUCTURE', big_txt='17', big_label='OHADA STATES', q='Angola is not one. Your DRC structure won’t copy-paste.',
       cost_title='Two legal systems', costs=['OHADA: 17 states, incl. the DRC and Congo', 'Angola: its own company law', 'Angola: its own investment law'],
       cost_src='Sources: OHADA.com · Wikipedia · PwC Angola · UNCTAD',
       steps_title='How we work', steps_sub='With JLF Advogados Associados, Luanda',
       steps=[['What your DRC entity does', 'Its role, written down'], ['The Angolan equivalent', 'Form and registrations that do the same job'],
              ['One group chart', 'A structure that holds in both countries']],
       gain=['No rework', 'Questions settled early', 'No surprise'], gain_line='You enter Angola on Angolan terms.'),
  dict(tag='ANGOLA · STRUCTURE', big_txt='17', big_label='ÉTATS OHADA', q='L’Angola n’en fait pas partie. Votre structure RDC ne se copie pas.',
       cost_title='Deux droits distincts', costs=['OHADA : 17 États, dont la RDC et le Congo', 'Angola : son propre droit des sociétés', 'Angola : son propre droit de l’investissement'],
       cost_src='Sources : OHADA.com · Wikipédia · PwC Angola · CNUCED',
       steps_title='Notre méthode', steps_sub='Avec JLF Advogados Associados, Luanda',
       steps=[['Le rôle de votre société RDC', 'Ce qu’elle fait, écrit noir sur blanc'], ['L’équivalent angolais', 'La forme et les enregistrements qui jouent le même rôle'],
              ['Un organigramme de groupe', 'Une structure valable dans les deux pays']],
       gain=['Aucune reprise', 'Questions réglées tôt', 'Aucune surprise'], gain_line='Vous entrez en Angola selon le droit angolais.'), hold=1.22)

# ===================== Sun 13/12 · Russia (English then French, no flag, no politics) =====================
V('13', ('Which-Entity-Signs', 'Quelle-Entite-Signe'), 'grad',
  [['q_open', 4.0], ['ctx_cards', 4.8], ['steps_outline', 8.6], ['gain_pills', 3.8], ['core_fade', 3.6], ['cta', 4.6]],
  dict(tag='DRC · MINING', q='Entering DRC mining?', q_sub='First decide which entity signs what.',
       cost_title='TWO RULES FROM DAY ONE', costs=['Mining Code, art. 71 bis: 10% Congolese', 'Subcontracting law, art. 6: Congolese capital', 'And a DRC head office'],
       cost_src='Sources: Chambers, 25/01/2024 · Mining Weekly, 22/07/2026 · ACP, 11/11/2026 · actualite.cd, 29/11/2026',
       steps_title='How we work', steps=[['The title-holding company', 'Under OHADA law, Congolese shareholding documented'],
                                         ['The service chain', 'Which services go to eligible Congolese subcontractors'],
                                         ['Who signs each contract', 'Decided contract by contract']],
       gain_line='A structure every regulator, bank and partner can read.', gain=GAIN3_EN),
  dict(tag='RDC · MINES', q='Entrer dans les mines en RDC ?', q_sub='Décidez d’abord quelle entité signe quoi.',
       cost_title='DEUX RÈGLES DÈS LE PREMIER JOUR', costs=['Code minier, art. 71 bis : 10 % de Congolais', 'Loi sur la sous-traitance, art. 6 : capitaux congolais', 'Et un siège en RDC'],
       cost_src='Sources : Chambers, 25/01/2024 · Mining Weekly, 22/07/2026 · ACP, 11/11/2026 · actualite.cd, 29/11/2026',
       steps_title='Notre méthode', steps=[['La société titulaire', 'Sous droit OHADA, part congolaise documentée'],
                                           ['La chaîne de services', 'Les services réservés aux sous-traitants congolais éligibles'],
                                           ['Qui signe chaque contrat', 'Décidé contrat par contrat']],
       gain_line='Une structure lisible par chaque régulateur, banque et partenaire.', gain=GAIN3_FR))

V('13', ('Arbitration-Seat', 'Siege-Arbitrage'), 'arcs',
  [['scene_open', 4.6], ['ctx_big', 4.4], ['steps_list', 8.6], ['gain_center', 3.6], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='DRC · ARBITRATION', scene=[['Year two. A dispute with your DRC partner.', I, 'Black', 84], ['Where is it decided?', G, 'Black', 92],
                                       ['The answer is in one clause.', S, 'ExtraBold', 56]],
       scene_icon='scales', scene_src='Arbitration seat: decide before you sign.',
       tgt_kicker='NEW YORK CONVENTION', tgt_big='03/02/2015', tgt_text='In force for the DRC.',
       tgt_note='Within OHADA, CCJA awards are recognised across member states.',
       tgt_src='Sources: UN/UNIS, 06/11/2014 · K&L Gates, 04/2015 · CCJA rules',
       steps_title='What we check', steps=[['The seat', 'Chosen with you, before the first draft'], ['The rules and language', 'Arbitration rules and language, fixed'],
                                           ['Where you will enforce', 'Where the assets are, so the award can be enforced there']],
       gain_line='A clause that works on the day you need it.', gain=GAIN3_EN),
  dict(tag='RDC · ARBITRAGE', scene=[['Deuxième année. Un litige avec votre partenaire en RDC.', I, 'Black', 80], ['Où sera-t-il tranché ?', G, 'Black', 92],
                                     ['La réponse tient dans une clause.', S, 'ExtraBold', 56]],
       scene_icon='scales', scene_src='Siège d’arbitrage : décidez avant de signer.',
       tgt_kicker='CONVENTION DE NEW YORK', tgt_big='03/02/2015', tgt_text='En vigueur pour la RDC.',
       tgt_note='Dans l’espace OHADA, les sentences CCJA sont reconnues dans les États membres.',
       tgt_src='Sources : ONU/UNIS, 06/11/2014 · K&L Gates, 04/2015 · règlement CCJA',
       steps_title='Ce que nous vérifions', steps=[['Le siège', 'Choisi avec vous, avant le premier projet'], ['Le règlement et la langue', 'Règlement d’arbitrage et langue, fixés'],
                                                   ['Là où vous exécuterez', 'Là où sont les actifs, pour que la sentence y soit exécutable']],
       gain_line='Une clause qui fonctionne le jour où vous en avez besoin.', gain=GAIN3_FR))

HERE = os.path.dirname(os.path.abspath(__file__))
for day, cs in DAYS.items():
    json.dump(cs, open(os.path.join(HERE, f'example_invest_{day}-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
    print(day, len(cs))
