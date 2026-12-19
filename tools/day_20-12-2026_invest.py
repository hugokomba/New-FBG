"""Investor videos published Sun 20/12/2026 (Russia), produced 19/12 by the Buffer scheduler (Videaste report missing) from the Strategist's scripts of 16/12 (A13 and no. 5). EN then FR, no Russian text.
python3 day_20-12-2026_invest.py OUTDIR  -> writes example_invest_20-12-2026.json (EN, FR) and example_invest_20-12-2026_ZH.json
then: python3 make_invest.py example_invest_20-12-2026.json ; VIDEO_LANG=ZH python3 make_invest.py example_invest_20-12-2026_ZH.json"""
import json, os, sys, re
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/out'
NB = '\xa0'
TEAM_EN = [['Smart Lawyer', 'Legal', 'sl_logo.png'], ['First Business Group', 'Market access · on site\nGovernment relations', 'fbg_logo.png']]
COMMON = {
 'EN': dict(lang='EN', music='music_intro1.wav', disclaimer='General information, not legal advice',
            core='We know the roadblocks before you hit them, and we clear them.', core_gold=['roadblocks', 'clear'],
            cta_pre='Talk to us before you commit:', cta_main='Book a free 15 min call', cta_alt='or DM us',
            gain_title='WHAT YOU GAIN', myth_chip='MYTH', real_chip='REALITY', of=' of ', team=TEAM_EN),
 'FR': dict(lang='FR', music='music_intro2.wav', disclaimer='Information générale, pas un conseil juridique',
            core='Nous connaissons les blocages avant que vous les rencontriez, et nous les neutralisons.', core_gold=['blocages', 'neutralisons'],
            cta_pre='Parlez-nous avant de vous engager :', cta_main='Réservez un appel gratuit de 15 min', cta_alt='ou écrivez-nous',
            gain_title='CE QUE VOUS GAGNEZ', myth_chip='MYTHE', real_chip='RÉALITÉ', of=' sur ',
            team=[['Smart Lawyer', 'Juridique', 'sl_logo.png'], ['First Business Group', 'Accès au marché · terrain\nRelations gouvernementales', 'fbg_logo.png']]),
 'ZH': dict(lang='ZH', music='music_intro1.wav', disclaimer='一般信息，非法律意见',
            core='我们在您遇到障碍之前就了解它们，并为您扫清障碍。', core_gold=[],
            cta_pre='在您做出承诺之前，先与我们沟通：', cta_main='预约15分钟免费通话', cta_alt='或私信我们',
            gain_title='您的收获', myth_chip='误区', real_chip='事实', of='/',
            team=[['Smart Lawyer', '法律服务', 'sl_logo.png'], ['First Business Group', '市场准入 · 实地执行\n政府关系', 'fbg_logo.png']]),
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
CFG, ZH = [], []
def V(subj, bg, scenes, en, fr, zh=None):
    for lang, d, sj in (('EN', en, subj[0]), ('FR', fr, subj[1])):
        c = dict(COMMON[lang]); c.update(d); c.update(bg=bg, scenes=scenes, hold=1.15, slow=1.1)
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{sj}_{lang}_20-12-2026_hugo.mp4')
        CFG.append(fix(c, lang == 'FR'))
    if zh:
        c = dict(COMMON['ZH']); c.update(zh); c.update(bg=bg, scenes=scenes, hold=0.98, slow=1.0)
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{subj[0]}_ZH_20-12-2026_hugo.mp4')
        ZH.append(c)




SRC1 = 'mediacongo, 02/12/2026 · RTNC, 03/12/2026'
# Investors 1 · A13 · a pause is not a waiver
V(('Pause-Not-Waiver', 'Pause-Pas-Dispense'), 'tri',
  [['q_open', 4.2], ['ctx_card', 5.0], ['step1', 3.2], ['step2', 3.6], ['step3', 3.2], ['gain_pills', 3.8], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='DRC · OUR APPROACH', q='The DRC paused routine checks. What does that really cover?', q_sub='A pause is not a waiver. Here is how we read it.',
       date='01/12/2026', date_what='Prime Minister’s letter: routine checks paused from 07/12/2026 to 23/01/2027',
       ctx1='Routine tax, para-fiscal and economic checks in companies are suspended.', ctx2='Taxes stay due. The full letter is not published online.', ctx_src='Sources: ' + SRC1,
       steps_title='HOW WE READ IT',
       steps=[['1 · What is paused', 'Routine checks, not obligations: taxes and filings stay due'],
              ['2 · What continues', 'Standardised-invoice checks, scheduled missions, a special waiver for serious fraud or urgency'],
              ['3 · What to prepare', 'Year-end accounts and the file ready for 24/01']],
       gain_line='You plan with what the text says, not with a rumour.', gain=['Full visibility', 'Informed decisions', 'No surprise on 24/01']),
  dict(tag='RDC · NOTRE APPROCHE', q='La RDC a suspendu les contrôles de routine. Que couvre vraiment cette pause ?', q_sub='Une pause n’est pas une dispense. Voici comment nous la lisons.',
       date='01/12/2026', date_what='Lettre de la Première ministre : contrôles de routine suspendus du 07/12/2026 au 23/01/2027',
       ctx1='Les contrôles fiscaux, parafiscaux et économiques de routine sont suspendus.', ctx2='Les impôts restent dus. Le texte intégral n’est pas publié en ligne.', ctx_src='Sources : ' + SRC1,
       steps_title='COMMENT NOUS LA LISONS',
       steps=[['1 · Ce qui est suspendu', 'Les contrôles de routine, pas les obligations : impôts et déclarations restent dus'],
              ['2 · Ce qui continue', 'Facture normalisée, missions programmées, dérogation en cas de fraude grave ou d’urgence'],
              ['3 · Ce qu’il faut préparer', 'Comptes de clôture et dossier prêt pour le 24/01']],
       gain_line='Vous planifiez avec ce que dit le texte, pas avec une rumeur.', gain=['Une visibilité complète', 'Des décisions éclairées', 'Aucune surprise le 24/01']))

SRC2 = 'IFRI, 04/2025 · Financial Afrik, 16/10/2018'
SRC3 = 'Radio Okapi, 14/11/2026 · Decrypt-eco, 28/04/2026'
# Investors 2 · no. 5 · private power for mines
V(('Power-For-Mines', 'Electricite-Mines'), 'arcs',
  [['law_open', 4.8], ['ctx_card', 4.6], ['step1', 3.4], ['step2', 3.4], ['step3', 3.4], ['gain_icons', 3.8], ['core_lines', 3.6], ['cta', 4.6]],
  dict(tag='DRC · ENERGY · MINING', hook='Can a private company power a DRC mine? Under which title?',
       doc_head='LAW No. 14/011 OF 17/06/2014 · ELECTRICITY SECTOR · SUMMARY',
       doc_lines=[['Private operators can invest along the chain:', False], ['produce, transport, distribute, import.', True], ['Under a regime of', False], ['concession, licence, authorisation or declaration.', True]],
       law_src='Sources: ' + SRC2,
       date='Law 14/011', date_what='Private power is legal. The title decides the rest.',
       ctx1='Implementing rules are still incomplete, analysts note.', ctx2='We check the applicable text, case by case.', ctx_src='Source: IFRI, 04/2025',
       steps_title='OUR ORDER',
       steps=[['1 · The right regime', 'Concession, licence, authorisation or declaration, before the model is built'],
              ['2 · Contracts that match the title', 'Supply, grid access and tariff, signed by the actual title holder'],
              ['3 · Eligible contractors', 'On site: at least 51\xa0% Congolese capital (ARSP) · ' + SRC3]],
       gain_line='You invest on a title that holds and contracts that match it.', gain=['A title that holds', 'Informed decisions', 'No surprise on site']),
  dict(tag='RDC · ÉNERGIE · MINES', hook='Une société privée peut-elle alimenter une mine en RDC ? Avec quel titre ?',
       doc_head='LOI N° 14/011 DU 17/06/2014 · SECTEUR DE L’ÉLECTRICITÉ · RÉSUMÉ',
       doc_lines=[['Le privé peut investir sur toute la chaîne :', False], ['produire, transporter, distribuer, importer.', True], ['Sous un régime de', False], ['concession, licence, autorisation ou déclaration.', True]],
       law_src='Sources : ' + SRC2,
       date='Loi 14/011', date_what='L’électricité privée est légale. Le titre décide du reste.',
       ctx1='Les textes d’application restent incomplets, selon les analystes.', ctx2='Nous vérifions le texte applicable, dossier par dossier.', ctx_src='Source : IFRI, 04/2025',
       steps_title='NOTRE ORDRE',
       steps=[['1 · Le bon régime', 'Concession, licence, autorisation ou déclaration, avant de bâtir le modèle'],
              ['2 · Des contrats au nom du titulaire', 'Fourniture, accès au réseau et tarif, signés par le vrai titulaire'],
              ['3 · Des prestataires éligibles', 'Sur site : 51\xa0% de capital congolais au moins (ARSP) · ' + SRC3]],
       gain_line='Vous investissez sur un titre solide et des contrats qui lui correspondent.', gain=['Un titre solide', 'Des décisions éclairées', 'Aucune surprise sur le site']))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(CFG, open(os.path.join(here, 'example_invest_20-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
    print('ok')
