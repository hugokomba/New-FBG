"""Investor videos published Tue 15/12/2026 (UAE + Qatar), produced 14/12 from the Strategist's scripts (A7 and bank no. 24).
python3 day_15-12-2026_invest.py OUTDIR  -> writes example_invest_15-12-2026.json (EN, FR) and example_invest_15-12-2026_ZH.json
then: python3 make_invest.py example_invest_15-12-2026.json ; VIDEO_LANG=ZH python3 make_invest.py example_invest_15-12-2026_ZH.json"""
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
        c = dict(COMMON[lang]); c.update(d); c.update(bg=bg, scenes=scenes, hold=1.2, slow=1.15)
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{sj}_{lang}_15-12-2026_hugo.mp4')
        CFG.append(fix(c, lang == 'FR'))
    if zh:
        c = dict(COMMON['ZH']); c.update(zh); c.update(bg=bg, scenes=scenes, hold=0.98, slow=1.0)
        c['out'] = os.path.join(OUT, f'SmartLawyer_INVEST_{subj[0]}_ZH_15-12-2026_hugo.mp4')
        ZH.append(c)

SRC1 = 'ARSP, 04/12/2026 · Actualite.cd, 05/12/2026'
# Investors 1 · A7 · (g) myth / reality
V(('What-We-Secure-First', 'Ce-Que-Nous-Securisons'), 'grad',
  [['myth_open', 4.6], ['ctx_cards', 4.4], ['steps_outline', 8.6], ['gain_center', 3.8], ['core_zoom', 3.6], ['cta', 4.6]],
  dict(tag='DRC · OUR APPROACH', myth='Moving fast in the DRC means skipping steps.', reality='Speed comes from the right order.',
       myth_src='Moving fast into the DRC? Here is what we secure first.',
       cost_title='ARSP · DECISION 41 · 04/12/2026',
       costs=['A major miner ordered to drop 21 ineligible contractors', 'Time lost at the end costs more…', '…than time taken at the start'],
       cost_src='Sources: ' + SRC1,
       steps_title='What we secure first',
       steps=[['The entity that signs', 'Its OHADA form, its registration, who holds the shares'],
              ['Every approval, listed upfront', 'Each licence, with the authority that issues it'],
              ['Every contractor checked', 'ARSP eligibility, before the first contract']],
       gain_line='Visibility, and no surprise at the first inspection.', gain=['Full visibility', 'Informed decisions', 'No surprise later']),
  dict(tag='RDC · NOTRE APPROCHE', myth='Aller vite en RDC, c’est sauter des étapes.', reality='La vitesse vient du bon ordre.',
       myth_src='Entrer vite en RDC ? Voici ce que nous sécurisons en premier.',
       cost_title='ARSP · DÉCISION N° 41 · 04/12/2026',
       costs=['Un grand minier doit rompre avec 21 sous-traitants non éligibles', 'Le temps perdu à la fin coûte plus…', '…que le temps pris au départ'],
       cost_src='Sources : ' + SRC1,
       steps_title='Ce que nous sécurisons d’abord',
       steps=[['La société qui signe', 'Sa forme OHADA, son immatriculation, qui détient les parts'],
              ['Chaque autorisation, listée d’avance', 'Chaque licence, avec l’autorité qui la délivre'],
              ['Chaque sous-traitant vérifié', 'Éligibilité ARSP, avant le premier contrat']],
       gain_line='De la visibilité, et aucune surprise au premier contrôle.', gain=['Une visibilité complète', 'Des décisions éclairées', 'Aucune surprise ensuite']),
  dict(tag='刚果（金） · 我们的方法', myth='在刚果（金）求快，就是跳过步骤。', reality='速度来自正确的顺序。',
       myth_src='想快速进入刚果（金）？这是我们首先要确保的。',
       cost_title='分包监管机构ARSP · 第41号决定 · 04/12/2026',
       costs=['一家大型矿企被责令终止与21家不合格分包商的合同', '最后损失的时间，代价更高……', '……远超开始时多花的时间'],
       cost_src='来源：ARSP，2026年12月4日 · Actualite.cd，2026年12月5日',
       steps_title='我们首先确保什么',
       steps=[['签约主体', 'OHADA公司形式、注册登记、股权持有人'],
              ['事先列明每一项审批', '每一项许可证及其签发机关'],
              ['逐一核查每家分包商', '签订首份合同前核查ARSP资格']],
       gain_line='全面掌握情况，首次检查不出意外。', gain=['全面掌握', '明智决策', '不出意外']))

# Investors 2 · bank no. 24 · (e) date / timeline
V(('Dubai-Holding', 'Holding-Dubai'), 'lines',
  [['dl_open', 4.8], ['ctx_card', 4.8], ['steps_cards', 8.6], ['gain_icons', 3.8], ['core_lines', 3.6], ['cta', 4.6]],
  dict(tag='DRC · HOLDING STRUCTURE', dl_kicker='Holding your DRC company from Dubai?', dl_big='30/10', dl_unit='2026',
       dl_text='UAE–DRC trade agreement (CEPA) in force', today_frac=0.42, tl_start='In force', tl_end='Your structure', tl_today='Today',
       dl_src='Sources: Khaleej Times · Gulf Today',
       date='30/10/2026', date_what='UAE–DRC CEPA in force', ctx1='It changes trade terms.',
       ctx2='It does not design your structure. Check three things first.', ctx_src='Sources: Khaleej Times · Gulf Today',
       steps_title='What we check', steps_sub='Dubai on top, Kinshasa below',
       steps=[['Who holds what', 'The Dubai entity, the DRC company, the licences and contracts'],
              ['The right OHADA form', 'Fitted to your governance and a future sale of shares'],
              ['How money comes in and out', 'Central Bank exchange rules. Any tax treaty: checked, never assumed']],
       gain_line='A clear chart, and no surprise at exit.', gain=['A clear chart', 'Informed decisions', 'No surprise at exit']),
  dict(tag='RDC · STRUCTURE DE DÉTENTION', dl_kicker='Votre société en RDC détenue depuis Dubaï ?', dl_big='30/10', dl_unit='2026',
       dl_text='Accord commercial Émirats-RDC (CEPA) en vigueur', today_frac=0.42, tl_start='En vigueur', tl_end='Votre structure', tl_today='Aujourd’hui',
       dl_src='Sources : Khaleej Times · Gulf Today',
       date='30/10/2026', date_what='CEPA Émirats-RDC en vigueur', ctx1='Il change les conditions des échanges.',
       ctx2='Il ne dessine pas votre structure. Vérifiez trois choses d’abord.', ctx_src='Sources : Khaleej Times · Gulf Today',
       steps_title='Ce que nous vérifions', steps_sub='Dubaï en haut, Kinshasa en bas',
       steps=[['Qui détient quoi', 'La société de Dubaï, la société en RDC, les licences et contrats'],
              ['La bonne forme OHADA', 'Selon votre gouvernance et une future cession de parts'],
              ['Comment circule l’argent', 'Change BCC. Convention fiscale : vérifiée, jamais supposée']],
       gain_line='Un organigramme clair, et aucune surprise à la sortie.', gain=['Un schéma clair', 'Des décisions éclairées', 'Sortie sans surprise']))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(CFG, open(os.path.join(here, 'example_invest_15-12-2026.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(ZH, open(os.path.join(here, 'example_invest_15-12-2026_ZH.json'), 'w'), ensure_ascii=False, indent=1)
    print('ok')
