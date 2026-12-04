#!/usr/bin/env python3
"""Fiches prospects en PDF (Smart Lawyer x First Business Group).

Usage : python3 prospect_pdf.py prospects.json sortie.pdf ["Titre"]
prospects.json = liste d'objets avec les clés :
  date, prospect, type, pays, marche, pourquoi, service, contact, statut
  (facultatif) score, message, heure_envoi, origine
Une fiche par prospect ; si la liste en contient plusieurs, une page de synthèse est ajoutée en tête.
"""
import json, sys, re, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer,
                                Table, TableStyle, KeepTogether, PageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

F = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("Sans", F + "LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", F + "LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Italic", F + "LiberationSans-Italic.ttf"))
from reportlab.lib.fonts import addMapping
addMapping("Sans", 0, 0, "Sans"); addMapping("Sans", 1, 0, "Sans-Bold"); addMapping("Sans", 0, 1, "Sans-Italic")

NAVY = colors.HexColor("#0B1F3A"); GOLD = colors.HexColor("#C9A227"); IVORY = colors.HexColor("#F7F4EC")
GREY = colors.HexColor("#5A6270"); GREEN = colors.HexColor("#1E8449"); RED = colors.HexColor("#B03A2E")
HERE = os.path.dirname(os.path.abspath(__file__))
LOGOS = [os.path.join(HERE, "logos", "sl_logo.png"), os.path.join(HERE, "logos", "fbg_logo.png")]

st = {
    "h1": ParagraphStyle("h1", fontName="Sans-Bold", fontSize=20, leading=24, textColor=NAVY, spaceAfter=4),
    "sub": ParagraphStyle("sub", fontName="Sans", fontSize=10, leading=13, textColor=GREY, spaceAfter=10),
    "name": ParagraphStyle("name", fontName="Sans-Bold", fontSize=14, leading=17, textColor=NAVY),
    "tag": ParagraphStyle("tag", fontName="Sans-Bold", fontSize=8.5, leading=11, textColor=GOLD),
    "lab": ParagraphStyle("lab", fontName="Sans-Bold", fontSize=8.5, leading=11, textColor=GREY),
    "txt": ParagraphStyle("txt", fontName="Sans", fontSize=9.5, leading=12.5, textColor=colors.black),
    "msg": ParagraphStyle("msg", fontName="Sans-Italic", fontSize=9.5, leading=12.5, textColor=NAVY),
    "cell": ParagraphStyle("cell", fontName="Sans", fontSize=8.5, leading=10.5),
    "cellb": ParagraphStyle("cellb", fontName="Sans-Bold", fontSize=8.5, leading=10.5, textColor=colors.white),
}

def esc(s):
    s = (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # liens [url] -> lien cliquable court
    def rep(m):
        u = m.group(1)
        dom = re.sub(r"^https?://(www\.)?", "", u).split("/")[0]
        return f'<link href="{u}" color="#1F5FAE"><u>{dom}</u></link>'
    return re.sub(r"\[(https?://[^\]\s]+)\]", rep, s)

def header_footer(c, doc):
    c.saveState()
    w, h = A4
    c.setFillColor(NAVY); c.rect(0, h - 14 * mm, w, 14 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont("Sans-Bold", 10)
    c.drawString(15 * mm, h - 9 * mm, "SMART LAWYER × FIRST BUSINESS GROUP")
    c.setFillColor(GOLD); c.setFont("Sans", 9)
    c.drawRightString(w - 15 * mm, h - 9 * mm, "Fiche prospect · confidentiel")
    x = 15 * mm
    for lg in LOGOS:
        if os.path.exists(lg):
            c.drawImage(lg, x, 6 * mm, height=9 * mm, width=18 * mm, preserveAspectRatio=True, mask="auto")
            x += 22 * mm
    c.setFillColor(GREY); c.setFont("Sans", 8)
    c.drawRightString(w - 15 * mm, 9 * mm, f"smartlawyer.cd · fbgroup.cd · page {doc.page}")
    c.restoreState()

def card(p):
    tag = " · ".join(t for t in [p.get("type", ""), p.get("pays", ""), p.get("marche", "")] if t)
    head = [Paragraph(esc(p.get("prospect", "")), st["name"]), Paragraph(esc(tag).upper(), st["tag"])]
    rows = []
    def add(lab, val, style="txt"):
        if val: rows.append([Paragraph(lab, st["lab"]), Paragraph(esc(val), st[style])])
    add("POURQUOI MAINTENANT", p.get("pourquoi"))
    add("CE QU'ON PROPOSE", p.get("service"))
    add("CONTACT PROFESSIONNEL", p.get("contact"))
    add("HEURE D'ENVOI CONSEILLÉE", p.get("heure_envoi"))
    add("PROJET DE MESSAGE", p.get("message"), "msg")
    add("ORIGINE", p.get("origine"))
    meta = f"Repéré le {p.get('date','')}"
    if p.get("score"): meta += f" · score {p['score']}/10"
    meta += f" · statut : {p.get('statut','À contacter')}"
    rows.append([Paragraph("SUIVI", st["lab"]), Paragraph(esc(meta), st["txt"])])
    t = Table(rows, colWidths=[42 * mm, 128 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                           ("LINEBELOW", (0, 0), (-1, -2), 0.3, colors.HexColor("#E3DED0"))]))
    box = Table([[head[0]], [head[1]], [Spacer(1, 3)], [t]], colWidths=[176 * mm])
    box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), IVORY), ("BOX", (0, 0), (-1, -1), 0.8, GOLD),
                             ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                             ("TOPPADDING", (0, 0), (0, 0), 8), ("BOTTOMPADDING", (0, -1), (-1, -1), 8)]))
    return KeepTogether([box, Spacer(1, 8)])

def summary(items, title):
    out = [Paragraph(esc(title), st["h1"])]
    part = [p for p in items if "PARTENAIRE" in (p.get("type") or "").upper()]
    out.append(Paragraph(f"{len(items)} prospects · {len(part)} cabinets et conseils partenaires · "
                         f"{len(items) - len(part)} investisseurs, entreprises et contacts directs. "
                         "Une fiche par prospect dans les pages suivantes, les plus récents d'abord.", st["sub"]))
    data = [[Paragraph(h, st["cellb"]) for h in ["#", "Prospect", "Type", "Pays", "Repéré", "Statut"]]]
    for i, p in enumerate(items, 1):
        data.append([Paragraph(str(i), st["cell"]), Paragraph(esc(p.get("prospect")), st["cell"]),
                     Paragraph(esc(p.get("type")), st["cell"]), Paragraph(esc(p.get("pays")), st["cell"]),
                     Paragraph(esc(p.get("date")), st["cell"]), Paragraph(esc(p.get("statut")), st["cell"])])
    t = Table(data, colWidths=[10 * mm, 46 * mm, 40 * mm, 34 * mm, 21 * mm, 25 * mm], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, IVORY]),
                           ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#D8D2C2"))]))
    out += [t, PageBreak()]
    return out

def build(items, path, title):
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=17 * mm, rightMargin=17 * mm, topMargin=22 * mm,
                          bottomMargin=20 * mm, title=title, author="Smart Lawyer × First Business Group")
    fr = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
    doc.addPageTemplates([PageTemplate(id="p", frames=[fr], onPage=header_footer)])
    story = []
    if len(items) > 1:
        story += summary(items, title)
    else:
        story += [Paragraph(esc(title), st["h1"]), Spacer(1, 4)]
    for p in items:
        story.append(card(p))
    doc.build(story)

if __name__ == "__main__":
    items = json.load(open(sys.argv[1]))
    title = sys.argv[3] if len(sys.argv) > 3 else "Nouveau prospect"
    build(items, sys.argv[2], title)
    print(f"OK {len(items)} -> {sys.argv[2]}")
