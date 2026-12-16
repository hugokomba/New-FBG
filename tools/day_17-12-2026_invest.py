"""Investor videos published Thu 17/12/2026 (United States), produced 16/12 from the Strategist's scripts (A9 and 'first annual audit 2027').
python3 day_17-12-2026_invest.py OUTDIR  -> writes example_invest_17-12-2026.json (EN, FR) and example_invest_17-12-2026_ZH.json
then: python3 make_invest.py example_invest_17-12-2026.json ; VIDEO_LANG=ZH python3 make_invest.py example_invest_17-12-2026_ZH.json"""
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
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{sj}_{lang}_17-12-2026_hugo.mp4')
        CFG.append(fix(c, lang == 'FR'))
    if zh:
        c = dict(COMMON['ZH']); c.update(zh); c.update(bg=bg, scenes=scenes, hold=0.98, slow=1.0)
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{subj[0]}_ZH_17-12-2026_hugo.mp4')
        ZH.append(c)


SRC1 = 'Actualite.cd, 11/12/2026 · The Rio Times, 12/12/2026'
# Investors 1 · A9 · (a) direct question, left-aligned, one step per screen
V(('Your-Deal-Stays-Yours', 'Votre-Projet-Reste-Le-Votre'), 'arcs',
  [['q_open', 4.2], ['ctx_card', 5.0], ['step1', 3.0], ['step2', 3.2], ['step3', 3.2], ['gain_center', 3.8], ['core_lines', 3.6], ['cta', 4.6]],
  dict(tag='DRC · OUR APPROACH', q='Who else will know about your DRC deal?', q_sub='Your project stays yours, from the first call.',
       date='10/12/2026', date_what='A DRC regulator decision on one mine’s suppliers',
       ctx1='Two days later, it was international news.', ctx2='In the DRC, information travels fast.', ctx_src='Sources: ' + SRC1,
       steps_title='HOW WE WORK',
       steps=[['Conflict check and NDA', 'Before we read a single document'],
              ['A need-to-know team', 'Legal with Smart Lawyer, on the ground with First Business Group'],
              ['You hear it from us first', 'Any issue, with options, before anything is filed']],
       gain_line='You decide what becomes public, and when.', gain=['Full visibility', 'Informed decisions', 'No surprise in the press']),
  dict(tag='RDC · NOTRE APPROCHE', q='Qui d’autre saura que vous investissez en RDC ?', q_sub='Votre projet reste le vôtre, dès le premier appel.',
       date='10/12/2026', date_what='Une décision d’un régulateur congolais sur les fournisseurs d’une mine',
       ctx1='Deux jours plus tard, elle faisait l’actualité internationale.', ctx2='En RDC, l’information circule vite.', ctx_src='Sources : ' + SRC1,
       steps_title='NOTRE MÉTHODE',
       steps=[['Conflits et confidentialité', 'Vérifiés et signés avant de lire le moindre document'],
              ['Une équipe restreinte', 'Le juridique avec Smart Lawyer, le terrain avec First Business Group'],
              ['Vous l’apprenez de nous d’abord', 'Tout écart, avec des options, avant tout dépôt']],
       gain_line='Vous décidez de ce qui devient public, et quand.', gain=['Une visibilité complète', 'Des décisions éclairées', 'Aucune surprise médiatique']),
  dict(tag='刚果（金） · 我们的方法', q='还有谁会知道您在刚果（金）的投资项目？', q_sub='从第一次通话起，您的项目只属于您。',
       date='10/12/2026', date_what='刚果（金）一家监管机构就一座矿山的供应商作出的决定',
       ctx1='两天后，它已成为国际新闻。', ctx2='在刚果（金），信息传播很快。', ctx_src='来源：Actualite.cd，2026年12月11日 · The Rio Times，2026年12月12日',
       steps_title='我们的工作方法',
       steps=[['利益冲突审查与保密协议', '在阅读任何文件之前完成'],
              ['仅限必要人员的团队', '法律由Smart Lawyer负责，实地由First Business Group负责'],
              ['您第一个从我们这里得知', '任何问题都附带方案，在提交任何文件之前告知']],
       gain_line='由您决定\n公开什么、何时公开。', gain=['全面掌握', '明智决策', '媒体上无意外']))

SRC2 = 'Kitco/Reuters, 30/09/2026 · Sikafinance, 29/09/2026 · Actualite.cd, 11/12/2026 · The Rio Times, 12/12/2026'
# Investors 2 · 'first annual audit 2027' · (d) concrete scene with a struck card
V(('First-Audit-2027', 'Premier-Audit-2027'), 'grad',
  [['scene_open', 4.6], ['ctx_list', 4.8], ['steps_cards', 8.6], ['gain_icons', 3.8], ['core_zoom', 3.6], ['cta', 4.6]],
  dict(tag='DRC · MINING · LOCAL CONTENT', scene_first=1, scene_icon='strike', strike_text='213 contracts',
       scene=[['2027. Audit day.', [201, 162, 39], 'Black', 104], ['Every subcontract is on the table.', [247, 244, 236], 'ExtraBold', 70],
              ['Is your file ready?', [247, 244, 236], 'ExtraBold', 70]],
       scene_src='Decision of 10/12/2026 · Sources: Actualite.cd, 11/12/2026 · The Rio Times, 12/12/2026',
       cost_title='ALREADY PUBLIC',
       costs=['From 2027: annual subcontracting and local-content audits for major miners',
              '10/12/2026: one mine ordered to end 213 contracts', 'Exact audit dates: not yet published'],
       cost_src='Sources: ' + SRC2,
       steps_title='How we work', steps_sub='Before the auditor asks',
       steps=[['Map every subcontract', 'Against the law: Congolese capital, DRC head office, or a documented exemption'],
              ['A proof file per contractor', 'Built and kept up to date'],
              ['Contracts that survive a change', 'Transition, termination, substitute supplier']],
       gain_line='You go into the audit knowing your file, and what is still open.', gain=['Full visibility', 'Informed decisions', 'No stop on site']),
  dict(tag='RDC · MINES · CONTENU LOCAL', scene_first=1, scene_icon='strike', strike_text='213 contrats',
       scene=[['2027. Jour d’audit.', [201, 162, 39], 'Black', 104], ['Chaque sous-traitance est sur la table.', [247, 244, 236], 'ExtraBold', 70],
              ['Votre dossier est-il prêt ?', [247, 244, 236], 'ExtraBold', 70]],
       scene_src='Décision du 10/12/2026 · Sources : Actualite.cd, 11/12/2026 · The Rio Times, 12/12/2026',
       cost_title='DÉJÀ PUBLIC',
       costs=['À partir de 2027 : audit annuel de sous-traitance et de contenu local pour les grands miniers',
              '10/12/2026 : une mine sommée de rompre 213 contrats', 'Dates exactes des audits : pas encore publiées'],
       cost_src='Sources : ' + SRC2,
       steps_title='Notre méthode', steps_sub='Avant que l’auditeur ne demande',
       steps=[['Chaque sous-traitance face à la loi', 'Capital congolais, siège en RDC, ou dérogation documentée'],
              ['Un dossier de preuve par prestataire', 'Constitué et tenu à jour'],
              ['Des contrats qui tiennent', 'Transition, résiliation, fournisseur de remplacement']],
       gain_line='Vous abordez l’audit en connaissant votre dossier, et ce qui reste ouvert.', gain=['Une visibilité complète', 'Des décisions éclairées', 'Aucun arrêt sur site']))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for c in ZH: c['hold'] = 0.84
    json.dump(CFG, open(os.path.join(here, 'example_invest_17-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(ZH, open(os.path.join(here, 'example_invest_17-12-2026_ZH.json'), 'w'), ensure_ascii=False, indent=1)
    print('ok')
