# Outils vidéo Smart Lawyer × First Business Group

- `make_alert.py config.json` : vidéo d'actualité, modèle ALERTE (fond bleu nuit, accents rouges).
- `make_promo.py config.json` : vidéo promo, modèle SOLUTION (fond ivoire, checklist verte).
- Musique : les deux pistes libres de droits fournies par Hugo (`music_intro1.wav`, `music_intro2.wav`), alternées automatiquement selon le nom du fichier, fondu d'entrée et de sortie. Ne jamais utiliser d'autre musique.
- Config : liste de dictionnaires (voir `example_*.json`) avec badge, hook, sub_hook (traduction, version EN seulement), context, sub_context, check_title, steps (3 × {t, s}), team, cta_kw, cta_line, cta_price, disclaimer, out.
- Espaces insécables (U+00A0) entre un nombre et son unité (« 200 M$ ») pour éviter les coupures de ligne.
- Sortie : MP4 H.264 1080x1920, 26,8 s, AAC 192 kb/s. Nommer `SmartLawyer_<sujet>_<EN|FR>_JJ-MM-AAAA_hugo.mp4` et pousser dans `media/`.
- URL publique pour Buffer : https://raw.githubusercontent.com/hugokomba/New-FBG/main/media/<fichier>
