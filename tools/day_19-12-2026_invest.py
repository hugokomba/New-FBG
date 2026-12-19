"""Investor videos published Sat 19/12/2026 (China, AJOUT CHINE 13/12), produced 19/12 by the Buffer scheduler (Videaste report missing) from the Strategist's scripts (A12 and no. 8).
python3 day_19-12-2026_invest.py OUTDIR  -> writes example_invest_19-12-2026.json (EN, FR) and example_invest_19-12-2026_ZH.json
then: python3 make_invest.py example_invest_19-12-2026.json ; VIDEO_LANG=ZH python3 make_invest.py example_invest_19-12-2026_ZH.json"""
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
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{sj}_{lang}_19-12-2026_hugo.mp4')
        CFG.append(fix(c, lang == 'FR'))
    if zh:
        c = dict(COMMON['ZH']); c.update(zh); c.update(bg=bg, scenes=scenes, hold=0.98, slow=1.0)
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{subj[0]}_ZH_19-12-2026_hugo.mp4')
        ZH.append(c)



SRC1 = 'Actualite.cd, 11/12/2026 · The Rio Times, 12/12/2026'
# Investors 1 · A12 · three registers, one step per screen
V(('Three-Registers', 'Trois-Registres'), 'dots',
  [['q_open', 4.2], ['ctx_card', 5.0], ['step1', 3.0], ['step2', 3.2], ['step3', 3.4], ['gain_center', 3.8], ['core_lines', 3.6], ['cta', 4.6]],
  dict(tag='DRC · OUR APPROACH', q='Before you sign in the DRC, what have you checked?', q_sub='Three registers, read in order, before any commitment.',
       date='10/12/2026', date_what='DRC subcontracting regulator (ARSP), decision No. 042',
       ctx1='213 subcontractors of one copper producer found ineligible.', ctx2='A corrective plan was required.', ctx_src='Sources: ' + SRC1,
       steps_title='WHAT WE READ FIRST',
       steps=[['1 · Trade register (RCCM)', 'Who you deal with: the company exists, who manages it, who owns it'],
              ['2 · Mining cadastre', 'The title is valid, and held in the name you were given'],
              ['3 · Subcontracting (ARSP)', 'Each contractor eligible under art. 6 of Law 17/001, or a written exemption']],
       gain_line='You decide with a file your board can read, not a surprise after signing.', gain=['Full visibility', 'Informed decisions', 'No surprise after signing']),
  dict(tag='RDC · NOTRE APPROCHE', q='Avant de signer en RDC, qu’avez-vous vérifié ?', q_sub='Trois registres, lus dans l’ordre, avant tout engagement.',
       date='10/12/2026', date_what='Autorité de la sous-traitance (ARSP), décision n° 042',
       ctx1='213 sous-traitants d’un producteur de cuivre jugés non éligibles.', ctx2='Un plan correctif a été exigé.', ctx_src='Sources : ' + SRC1,
       steps_title='CE QUE NOUS LISONS D’ABORD',
       steps=[['1 · Registre du commerce (RCCM)', 'Avec qui vous traitez : la société existe, qui la dirige, qui la détient'],
              ['2 · Cadastre minier', 'Le titre est valide, et inscrit au nom qu’on vous a donné'],
              ['3 · Sous-traitance (ARSP)', 'Chaque prestataire éligible selon l’art. 6 de la loi 17/001, ou une dérogation écrite']],
       gain_line='Vous décidez avec un dossier lisible par votre conseil, pas avec une surprise après la signature.', gain=['Une visibilité complète', 'Des décisions éclairées', 'Aucune surprise après la signature']))

SRC2 = 'Law No. 004/2002 of 21/02/2002 (Investment Code) · Leganet · Aceris Law'
SRC2F = 'Loi n° 004/2002 du 21/02/2002 (Code des investissements) · Leganet · Aceris Law'
# Investors 2 · no. 8 · ANAPI, highlighted law card
V(('Investment-Code-ANAPI', 'Code-Investissements-ANAPI'), 'lines',
  [['law_open', 4.8], ['ctx_card', 4.6], ['step1', 3.2], ['step2', 3.2], ['step3', 3.4], ['gain_icons', 3.8], ['core_zoom', 3.6], ['cta', 4.6]],
  dict(tag='DRC · INVESTMENT CODE', hook='Does the DRC Investment Code even cover your project?',
       doc_head='LAW 004/2002 · DRC INVESTMENT CODE · ARTICLE 3 · SUMMARY',
       doc_lines=[['Outside the Code, under their own laws:', False], ['mining and hydrocarbons,', True], ['banks and insurance,', True], ['trading.', True]],
       law_src='Source: ' + SRC2,
       date='Law 004/2002', date_what='Withdrawn approval: incentives fall, exempted taxes become due, with penalties (art. 34, 36)',
       ctx1='A revision is under discussion.', ctx2='No text is published: the 2002 law applies.', ctx_src='Source: ' + SRC2,
       steps_title='OUR ORDER',
       steps=[['1 · Which law governs your project', 'The Code or a sector law, before any incentive enters your model'],
              ['2 · The ANAPI file first', 'Through the single window, before you commit capital'],
              ['3 · Obligations kept', 'Tracked against the approved programme']],
       gain_line='You build your model on the right law, with no surprise at the first audit.', gain=['The right law', 'Informed decisions', 'No surprise at the audit']),
  dict(tag='RDC · CODE DES INVESTISSEMENTS', hook='Le Code des investissements couvre-t-il votre projet ?',
       doc_head='LOI 004/2002 · CODE DES INVESTISSEMENTS · ARTICLE 3 · RÉSUMÉ',
       doc_lines=[['Hors du Code, sous leurs propres lois :', False], ['les mines et les hydrocarbures,', True], ['les banques et les assurances,', True], ['le commerce.', True]],
       law_src='Source : ' + SRC2F,
       date='Loi 004/2002', date_what='Agrément retiré : les avantages tombent, les impôts exonérés deviennent exigibles, avec pénalités (art. 34 et 36)',
       ctx1='Une révision est en discussion.', ctx2='Aucun texte publié : la loi de 2002 s’applique.', ctx_src='Source : ' + SRC2F,
       steps_title='NOTRE ORDRE',
       steps=[['1 · Quelle loi régit votre projet', 'Le Code ou une loi sectorielle, avant qu’un avantage n’entre dans votre modèle'],
              ['2 · Le dossier ANAPI d’abord', 'Par le guichet unique, avant d’engager le capital'],
              ['3 · Les obligations tenues', 'Suivies face au programme agréé']],
       gain_line='Vous bâtissez votre modèle sur la bonne loi, sans surprise au premier contrôle.', gain=['La bonne loi', 'Des décisions éclairées', 'Aucune surprise au contrôle']))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(CFG, open(os.path.join(here, 'example_invest_19-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
    print('ok')
