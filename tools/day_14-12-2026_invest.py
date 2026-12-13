"""Investor videos published Mon 14/12/2026 (United States), produced 13/12 from the Strategist's scripts (A4 and bank no. 3).
python3 day_14-12-2026_invest.py OUTDIR  -> writes example_invest_14-12-2026.json, then: python3 make_invest.py example_invest_14-12-2026.json"""
import json, os, sys, re
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
NB = ' '
COMMON = {
 'EN': dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice',
            core='We know the roadblocks before you hit them, and we clear them.', core_gold=['roadblocks', 'clear'],
            cta_pre='Talk to us before you commit:', cta_main='Book a free 15 min call', cta_alt='or DM us',
            gain_title='WHAT YOU GAIN', myth_chip='MYTH', real_chip='REALITY', of=' of ',
            team=[['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'Market access · on site\nGovernment relations', 'fbg_logo.png']]),
 'FR': dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique',
            core='Nous connaissons les blocages avant que vous les rencontriez, et nous les neutralisons.', core_gold=['blocages', 'neutralisons'],
            cta_pre='Parlez-nous avant de vous engager :', cta_main='Réservez un appel gratuit de 15 min', cta_alt='ou écrivez-nous',
            gain_title='CE QUE VOUS GAGNEZ', myth_chip='MYTHE', real_chip='RÉALITÉ', of=' sur ',
            team=[['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Accès au marché · terrain\nRelations gouvernementales', 'fbg_logo.png']]),
}
def nb(s, fr):
    s = s.replace('15 min', '15' + NB + 'min')
    if fr:
        s = re.sub(r' ([?:!;%»])', NB + r'\1', s); s = s.replace('« ', '«' + NB)
    return s
def fix(o, fr):
    if isinstance(o, str): return nb(o, fr)
    if isinstance(o, list): return [fix(x, fr) for x in o]
    if isinstance(o, dict): return {k: (v if k in ('out', 'music', 'bg') else fix(v, fr)) for k, v in o.items()}
    return o
CFG = []
def V(subj, bg, scenes, en, fr):
    for lang, d, sj in (('EN', en, subj[0]), ('FR', fr, subj[1])):
        c = dict(COMMON[lang]); c.update(d); c.update(bg=bg, scenes=scenes, hold=1.2, slow=1.15)
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{sj}_{lang}_14-12-2026_hugo.mp4')
        CFG.append(fix(c, lang == 'FR'))

# Investors 1 · A4 · (h) map / route Washington -> Kinshasa
V(('Before-Not-After', 'Avant-Pas-Apres'), 'dots',
  [['map_open', 4.4], ['ctx_big', 4.6], ['steps_frise', 8.6], ['gain_icons', 3.8], ['core_fade', 3.6], ['cta', 4.6]],
  dict(tag='DRC · OUR APPROACH', pins=['Washington', 'Kinshasa'], q='When is the right time to call a DRC lawyer?',
       q_sub='Before you sign. Not after.',
       tgt_kicker='AN EXAMPLE', tgt_big='29/06/2026', tgt_text='The DRC bans copper and cobalt concentrate exports.',
       tgt_note='Waivers exist. Their criteria are not published.',
       tgt_src='Sources: Reuters via TimesLive, 06/08/2026 · Ecomatin, 07/08/2026',
       steps_title='How we work',
       steps=[['Map every permit', 'Every approval your project depends on'],
              ['Check each rule twice', 'Against the official text and two dated sources'],
              ['Track what is unpublished', 'Listed in writing, then followed']],
       gain_line='You decide with the full picture.', gain=['Full visibility', 'Informed decisions', 'No surprise later']),
  dict(tag='RDC · NOTRE APPROCHE', pins=['Washington', 'Kinshasa'], q='Quel est le bon moment pour appeler un avocat en RDC ?',
       q_sub='Avant de signer. Pas après.',
       tgt_kicker='UN EXEMPLE', tgt_big='29/06/2026', tgt_text='La RDC interdit l’export des concentrés de cuivre et de cobalt.',
       tgt_note='Des dérogations existent. Leurs critères ne sont pas publiés.',
       tgt_src='Sources : Reuters via TimesLive, 06/08/2026 · Ecomatin, 07/08/2026',
       steps_title='Notre méthode',
       steps=[['Cartographier chaque permis', 'Chaque autorisation dont dépend votre projet'],
              ['Vérifier chaque règle', 'Sur le texte officiel et deux sources datées'],
              ['Suivre l’inconnu', 'Ce qui n’est pas publié, listé puis suivi']],
       gain_line='Vous décidez avec toute la carte en main.', gain=['Une visibilité complète', 'Des décisions éclairées', 'Aucune surprise ensuite']))

# Investors 2 · bank no. 3 · (c) highlighted text (summary of a closing condition)
V(('Mining-Title-Registry', 'Titre-Minier-Cadastre'), 'tri',
  [['law_open', 4.8], ['ctx_card', 4.6], ['step1', 3.0], ['step2', 3.0], ['step3', 3.0], ['gain_pills', 3.6], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='DRC · MINING', hook='Is the DRC mining title you are buying really registered?',
       doc_head='MAJOR MINER · RELEASE OF 18/02/2026 · SUMMARY',
       doc_lines=[['A land-access deal in the DRC.', False], ['Closing subject to registering', True], ['the lease agreements', False], ['in the mining cadastre.', True]],
       law_src='Sources: the miner’s release · Miningmx, 18/02/2026',
       date='Feb 2026', date_what='Closing tied to registration at the mining cadastre',
       ctx1='Signed is not registered.', ctx2='So we start at the registry, before you pay.',
       ctx_src='Sources: the miner’s release · Miningmx, 18/02/2026',
       steps_title='What we check',
       steps=[['The title at CAMI', 'Holder, perimeter and validity, matched'],
              ['Registered, not just signed', 'Every lease or transfer, at the registry'],
              ['A condition of closing', 'Registration written into the deal']],
       gain_line='You pay for a title the registry recognises.', gain=['A clear title', 'Informed decisions', 'No surprise after closing']),
  dict(tag='RDC · MINES', hook='Le titre minier que vous rachetez est-il vraiment inscrit ?',
       doc_head='GRAND GROUPE MINIER · COMMUNIQUÉ DU 18/02/2026 · RÉSUMÉ',
       doc_lines=[['Un accord d’accès aux terrains en RDC.', False], ['Clôture soumise à l’inscription', True], ['des contrats d’amodiation', False], ['au cadastre minier.', True]],
       law_src='Sources : communiqué du groupe · Miningmx, 18/02/2026',
       date='Févr. 2026', date_what='Une clôture liée à l’inscription au cadastre minier',
       ctx1='Signé n’est pas inscrit.', ctx2='Nous commençons donc par le cadastre, avant que vous payiez.',
       ctx_src='Sources : communiqué du groupe · Miningmx, 18/02/2026',
       steps_title='Ce que nous vérifions',
       steps=[['Le titre au CAMI', 'Titulaire, périmètre et validité, vérifiés'],
              ['Inscrit, pas seulement signé', 'Chaque amodiation ou cession, au cadastre'],
              ['Une condition de clôture', 'L’inscription écrite dans l’accord']],
       gain_line='Vous payez un titre que le cadastre reconnaît.', gain=['Un titre clair', 'Des décisions éclairées', 'Aucune surprise ensuite']))

if __name__ == '__main__':
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'example_invest_14-12-2026.json')
    json.dump(CFG, open(p, 'w'), ensure_ascii=False, indent=1); print(p)
