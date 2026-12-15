"""Investor videos published Wed 16/12/2026 (France, Netherlands, Italy), produced 15/12 from the Strategist's scripts (A8 and bank no. 13).
python3 day_16-12-2026_invest.py OUTDIR  -> writes example_invest_16-12-2026.json (EN, FR) and example_invest_16-12-2026_ZH.json
then: python3 make_invest.py example_invest_16-12-2026.json ; VIDEO_LANG=ZH python3 make_invest.py example_invest_16-12-2026_ZH.json"""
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
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{sj}_{lang}_16-12-2026_hugo.mp4')
        CFG.append(fix(c, lang == 'FR'))
    if zh:
        c = dict(COMMON['ZH']); c.update(zh); c.update(bg=bg, scenes=scenes, hold=0.98, slow=1.0)
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{subj[0]}_ZH_16-12-2026_hugo.mp4')
        ZH.append(c)


SRC1 = 'AFA, guide 09/2026 · AMF, 17/02/2017'
# Investors 1 · A8 · (b) giant figure
V(('Five-Questions-Adviser', 'Cinq-Questions-Conseil'), 'dots',
  [['big_open', 4.4], ['ctx_card', 4.8], ['q5_list', 6.0], ['steps_list', 8.0], ['gain_pills', 3.8], ['core_words', 3.6], ['cta', 4.6]],
  dict(tag='DRC · COMPLIANCE', big_txt='10', big_label='years of France’s Sapin II law', arc_deg=360,
       q='Your compliance team will ask about your DRC adviser. Ready?',
       date='09/12/2016', date_what='Sapin II law · Article 17',
       ctx1='Large companies must assess their intermediaries for corruption risk.',
       ctx2='Your adviser in Kinshasa is one of them.', ctx_src='Sources: ' + SRC1,
       q5_title='Five questions to ask', q5=['Is the mandate written?', 'Are fees fixed or staged?', 'Will anything go to a public official?',
                                          'Is every fact checked twice?', 'What is still uncertain?'],
       steps_title='Our answers, in writing',
       steps=[['Mandate and fees in writing', 'A written mandate, fixed or staged fees'],
              ['Nothing to any official', 'No payment or gift, ever. First Business Group works with the institutions on that basis'],
              ['Two sources per fact', 'And every open point in writing']],
       gain_line='A file your auditors can read, before the first meeting.', gain=['Full visibility', 'Informed decisions', 'No surprise at audit']),
  dict(tag='RDC · CONFORMITÉ', big_txt='10', big_label='ans de la loi Sapin II', arc_deg=360,
       q='Votre conformité vous interrogera sur votre conseil en RDC. Prêt ?',
       date='09/12/2016', date_what='Loi Sapin II · article 17',
       ctx1='Les grandes entreprises doivent évaluer leurs intermédiaires face au risque de corruption.',
       ctx2='Votre conseil à Kinshasa en fait partie.', ctx_src='Sources : ' + SRC1,
       q5_title='Cinq questions à poser', q5=['Le mandat est-il écrit ?', 'Honoraires fixes ou par étapes ?', 'Quelque chose ira-t-il à un agent public ?',
                                           'Chaque fait est-il vérifié deux fois ?', 'Qu’est-ce qui reste incertain ?'],
       steps_title='Nos réponses, par écrit',
       steps=[['Mandat et honoraires écrits', 'Un mandat écrit, des honoraires fixes ou par étapes'],
              ['Rien pour un agent public', 'Ni paiement ni cadeau, jamais : la règle de First Business Group'],
              ['Deux sources par fait', 'Et chaque point ouvert par écrit']],
       gain_line='Un dossier lisible par vos auditeurs, avant le premier rendez-vous.', gain=['Une visibilité complète', 'Des décisions éclairées', 'Aucune surprise à l’audit']),
  dict(tag='刚果（金） · 合规', big_txt='10', big_label='法国《萨潘第二法》实施十周年', arc_deg=360,
       q='您的合规团队会问起您在刚果（金）的顾问。准备好了吗？',
       date='09/12/2016', date_what='《萨潘第二法》第17条',
       ctx1='大型企业必须评估其中介机构的腐败风险。',
       ctx2='您在金沙萨的顾问就是其中之一。', ctx_src='来源：AFA指南，2026年9月 · AMF，2017年2月17日',
       q5_title='要问的五个问题', q5=['委托是否有书面合同？', '费用是固定还是分阶段？', '是否会有任何款项给公职人员？',
                                  '每个事实是否经过两次核实？', '还有哪些不确定之处？'],
       steps_title='我们的书面回答',
       steps=[['委托与费用均有书面约定', '书面委托，固定或分阶段收费'],
              ['不向任何公职人员支付', '绝不付款或送礼。First Business Group在此基础上与各机构合作'],
              ['每个事实两个来源', '每个未决问题均以书面说明']],
       gain_line='首次会面前，备好审计师能看懂的档案。', gain=['全面掌握', '明智决策', '审计无意外']))

SRC2 = 'WIPO · OAPI'
# Investors 2 · bank no. 13 · (f) before / after split screen
V(('Trademark-Two-Congos', 'Marque-Deux-Congo'), 'tri',
  [['split_open', 4.8], ['ctx_big', 4.8], ['steps_frise', 8.6], ['gain_icons', 3.8], ['core_fade', 3.6], ['cta', 4.6]],
  dict(tag='CONGO + DRC · TRADEMARKS', top_chip='BRAZZAVILLE', top='Your brand: protected.', top_note='One OAPI filing counts in each member state.',
       bot_chip='KINSHASA', bot='Your brand: protected?', bot_note='The DRC is not an OAPI member.',
       tgt_kicker='Bangui Agreement · OAPI', tgt_big='17', tgt_text='member states, Congo-Brazzaville included',
       tgt_note='The DRC is not one of them: its own law, its own filing.', tgt_src='Sources: ' + SRC2,
       steps_title='How we work',
       steps=[['Search both registers', 'Earlier marks, in Brazzaville and in Kinshasa'],
              ['File with OAPI', 'Covers Congo-Brazzaville and the other member states'],
              ['File separately in Kinshasa', 'Under DRC law (Law 82-001 of 07/01/1982)']],
       gain_line='One brand, both banks of the river, no gap.', gain=['Full visibility', 'Informed decisions', 'No gap in protection']),
  dict(tag='CONGO + RDC · MARQUES', top_chip='BRAZZAVILLE', top='Votre marque : protégée.', top_note='Un dépôt OAPI vaut dépôt national dans chaque État membre.',
       bot_chip='KINSHASA', bot='Votre marque : protégée ?', bot_note='La RDC n’est pas membre de l’OAPI.',
       tgt_kicker='Accord de Bangui · OAPI', tgt_big='17', tgt_text='États membres, dont le Congo-Brazzaville',
       tgt_note='La RDC n’en fait pas partie : sa propre loi, son propre dépôt.', tgt_src='Sources : OMPI · OAPI',
       steps_title='Notre méthode',
       steps=[['Recherche dans les deux registres', 'Marques antérieures, à Brazzaville et à Kinshasa'],
              ['Dépôt à l’OAPI', 'Couvre le Congo-Brazzaville et les autres États membres'],
              ['Dépôt distinct à Kinshasa', 'Selon le droit congolais (loi 82-001 du 07/01/1982)']],
       gain_line='Une marque, les deux rives du fleuve, sans trou.', gain=['Une visibilité complète', 'Des décisions éclairées', 'Aucun trou de protection']))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for c in ZH: c['hold'] = 0.84
    json.dump(CFG, open(os.path.join(here, 'example_invest_16-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(ZH, open(os.path.join(here, 'example_invest_16-12-2026_ZH.json'), 'w'), ensure_ascii=False, indent=1)
    print('ok')
