"""Build Zain Ul Abidin's one-page CV as a PDF.

Design rules used here (from 2026 AI-engineer CV guidance):
  - one page, single column, real selectable text (ATS safe)
  - evidence first: internship, then projects with a result in each line
  - grouped skills, no scores, no bars
  - every link works and is written in full

Run:  /tmp/pdfenv/bin/python cv/build_cv.py
Out:  Zain-Ul-Abidin-CV.pdf
"""
import os

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, HRFlowable, KeepTogether,
                                PageTemplate, Paragraph, Spacer)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "cv", "fonts")
OUT = os.path.join(ROOT, "Zain-Ul-Abidin-CV.pdf")

INK = HexColor("#14120F")
SOFT = HexColor("#5D564B")
ACCENT = HexColor("#C24A24")
LINE = HexColor("#D8D0C0")

for name, file in {
    "Inter": "Inter-Regular.ttf",
    "Inter-Md": "Inter-Medium.ttf",
    "Inter-Sb": "Inter-SemiBold.ttf",
    "Inter-Bd": "Inter-Bold.ttf",
    "Inter-It": "Inter-Italic.ttf",
    "Display-Bd": "InterDisplay-Bold.ttf",
    "Display-Sb": "InterDisplay-SemiBold.ttf",
}.items():
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONTS, file)))
pdfmetrics.registerFontFamily("Inter", normal="Inter", bold="Inter-Bd",
                              italic="Inter-It", boldItalic="Inter-Bd")

W, H = A4
M_L, M_R, M_T, M_B = 44, 44, 36, 30
CW = W - M_L - M_R

S = {
    "name": ParagraphStyle("name", fontName="Display-Bd", fontSize=23.5, leading=24,
                           textColor=INK, spaceAfter=0),
    "role": ParagraphStyle("role", fontName="Inter-Md", fontSize=9.4, leading=12,
                           textColor=ACCENT, spaceBefore=3),
    "contact": ParagraphStyle("contact", fontName="Inter", fontSize=7.9, leading=11.4,
                              textColor=SOFT, spaceBefore=5),
    "sec": ParagraphStyle("sec", fontName="Inter-Sb", fontSize=8.1, leading=9,
                          textColor=ACCENT, spaceBefore=0, spaceAfter=0),
    "body": ParagraphStyle("body", fontName="Inter", fontSize=9.0, leading=13.0,
                           textColor=HexColor("#2B2721"), alignment=TA_LEFT),
    "bullet": ParagraphStyle("bullet", fontName="Inter", fontSize=9.0, leading=13.0,
                             textColor=HexColor("#2B2721"), leftIndent=10,
                             bulletIndent=0.5, bulletFontName="Inter", bulletFontSize=9.0,
                             spaceBefore=1.2),
    "job": ParagraphStyle("job", fontName="Inter-Sb", fontSize=9.8, leading=12.4,
                          textColor=INK),
    "sub": ParagraphStyle("sub", fontName="Inter", fontSize=8.2, leading=10.8,
                          textColor=SOFT, spaceBefore=1.4),
    "proj": ParagraphStyle("proj", fontName="Inter-Sb", fontSize=9.4, leading=12,
                           textColor=INK, spaceBefore=7),
    "projbody": ParagraphStyle("projbody", fontName="Inter", fontSize=8.9, leading=12.4,
                               textColor=HexColor("#2B2721"), spaceBefore=1.6),
    "skill": ParagraphStyle("skill", fontName="Inter", fontSize=8.9, leading=12.8,
                            textColor=HexColor("#2B2721"), spaceBefore=2.2),
}


def sec(title):
    return [Spacer(1, 11),
            Paragraph(title.upper(), S["sec"]),
            HRFlowable(width="100%", thickness=0.8, color=LINE,
                       spaceBefore=2.4, spaceAfter=5.4)]


def bullet(text):
    return Paragraph(text, S["bullet"], bulletText="•")


def link(url, label=None):
    return f'<link href="{url}" color="#C24A24">{label or url}</link>'


story = []

# ---------- header ----------
story.append(Paragraph("Zain Ul Abidin", S["name"]))
story.append(Paragraph("Gen AI &amp; ML Engineer — LLM agents, RAG systems and computer vision",
                       S["role"]))
story.append(Paragraph(
    "fiverrzain03@gmail.com &nbsp;·&nbsp; 0317-4367831 &nbsp;·&nbsp; Kasur, Punjab, Pakistan · On-site · Remote<br/>"
    + link("https://linkedin.com/in/zain-ul-abidin-rubani", "linkedin.com/in/zain-ul-abidin-rubani")
    + " &nbsp;·&nbsp; " + link("https://github.com/zainulabidinrubani", "github.com/zainulabidinrubani")
    + " &nbsp;·&nbsp; " + link("https://zainulabidinrubani.github.io/zain-ul-abidin/",
                               "zainulabidinrubani.github.io/zain-ul-abidin"),
    S["contact"]))
story.append(HRFlowable(width="100%", thickness=1.1, color=INK, spaceBefore=7, spaceAfter=0))

# ---------- summary ----------
story += sec("Summary")
story.append(Paragraph(
    "Gen AI and ML engineer, and BS Software Engineering student at Virtual University. I build LLM "
    "agents, RAG systems and computer-vision models end to end, then measure them so they hold up "
    "outside a notebook. I completed a Gen AI / ML internship at Excellence Code Solution in November "
    "2026. Open to on-site, hybrid or remote roles, and available immediately.", S["body"]))

# ---------- experience ----------
story += sec("Experience")
story.append(KeepTogether([
    Paragraph("Gen AI / ML Engineer (Intern) — Excellence Code Solution", S["job"]),
    Paragraph("Lahore, Pakistan &nbsp;·&nbsp; Sep 2026 – Nov 2026 &nbsp;·&nbsp; Completed", S["sub"]),
    Spacer(1, 3),
    bullet("Built RAG systems and tool-using AI agents for internal workflows in Python, LangChain and FastAPI."),
    bullet("Owned prompt design, the retrieval step and the evaluation of each flow, so answers stayed grounded in company data."),
    bullet("Took the work from prototype to a deployed service, including the API, the data layer and the handover notes."),
]))

# ---------- projects ----------
story += sec("Selected projects")

projects = [
    ("01 &nbsp;Leave Management AI Agent",
     'Python, FastAPI, LangChain, LangGraph, Groq, Supabase &nbsp;·&nbsp; '
     + link("https://github.com/zainulabidinrubani/Leave-Agent", "code"),
     "Conversational agent that checks an employee's leave balance, files the request and emails the "
     "manager one-click approve or reject links. Balance and confirmation update on their own. "
     "Live at " + link("https://leaveagent.vercel.app/", "leaveagent.vercel.app") + "."),
    ("02 &nbsp;Movie Dekh — recommender with an LLM agent",
     'Python, Pandas, Groq, Serper, TMDB API &nbsp;·&nbsp; '
     + link("https://github.com/zainulabidinrubani/Movie_dekh", "code"),
     "Recommends films from a mood or a loose scene description, and answers movie questions. "
     "Combines NLP ranking with live search. Live at " + link("https://movie-dekh.onrender.com/", "movie-dekh.onrender.com") + "."),
    ("03 &nbsp;Helmet Detection",
     'TensorFlow, Keras, OpenCV, MobileNetV3 &nbsp;·&nbsp; '
     + link("https://github.com/zainulabidinrubani/Helemet_detection", "code"),
     "Real-time helmet detection on a live webcam feed. Transfer learning raised accuracy from about "
     "70% (CNN from scratch) to 95% (MobileNetV2 86%, EfficientNetB0 90%, MobileNetV3 95%)."),
    ("04 &nbsp;Palm Tree Counter",
     'YOLO26, Ultralytics, Roboflow, OpenCV &nbsp;·&nbsp; '
     + link("https://github.com/zainulabidinrubani", "code"),
     "Detects and counts palm trees in drone video, frame by frame, using transfer learning on a "
     "small labelled set."),
    ("05 &nbsp;Restaurant RAG Chatbot",
     'RAG, LangChain, FastAPI, Python &nbsp;·&nbsp; '
     + link("https://github.com/zainulabidinrubani/Brim-Burgers", "code"),
     "Grounded answers over menu and policy documents, with cited sources and no invented prices."),
]
for title, stack, body in projects:
    story.append(KeepTogether([
        Paragraph(f'{title} <font name="Inter" size="7.9" color="#5D564B">&nbsp; {stack}</font>', S["proj"]),
        Paragraph(body, S["projbody"]),
    ]))

# ---------- skills ----------
story += sec("Technical skills")
skills = [
    ("Gen AI", "LLMs, RAG, AI agents, LangChain, LangGraph, prompt engineering, Groq, embeddings, vector databases"),
    ("ML &amp; vision", "TensorFlow, Keras, Scikit-learn, OpenCV, YOLO, NLP, transfer learning, model evaluation"),
    ("Languages &amp; data", "Python, C++, Pandas, Matplotlib"),
    ("Backend &amp; deploy", "FastAPI, REST APIs, Supabase (Postgres), Render, Vercel, Git"),
]
for label, items in skills:
    story.append(Paragraph(f'<font name="Inter-Sb">{label}</font> &nbsp; {items}', S["skill"]))

# ---------- education ----------
story += sec("Education")
story.append(Paragraph("BS Computer Software Engineering — Virtual University", S["job"]))
story.append(Paragraph("2024 – Present", S["sub"]))
story.append(Spacer(1, 3.5))
story.append(Paragraph("ICS Computer Science — KIPS Education System", S["job"]))
story.append(Paragraph("2022", S["sub"]))

# ---------- certificates ----------
story += sec("Certifications")
story.append(Paragraph(
    "AI Engineering — PNY Trainings (2026) &nbsp;·&nbsp; Generative AI Mastermind — Outskill "
    "&nbsp;·&nbsp; RAG Engineering — BeyondTahir Academy (Oct 2026) &nbsp;·&nbsp; Introduction to "
    "Generative AI — BeyondTahir Academy (Oct 2026) &nbsp;·&nbsp; Prompt Engineering — BeyondTahir "
    "Academy · IBM (Nov 2026) &nbsp;·&nbsp; AI Using Python — DigiSkills (Nov 2026) &nbsp;·&nbsp; "
    "Introduction to JIRA — Simplilearn (Nov 2026) &nbsp;·&nbsp; Agile Project Management Using JIRA "
    "— Simplilearn (Nov 2026) &nbsp;·&nbsp; C++ Essentials 1 — Cisco Networking Academy (May 2025)",
    S["body"]))

doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=M_L, rightMargin=M_R,
                      topMargin=M_T, bottomMargin=M_B,
                      title="Zain Ul Abidin — Gen AI & ML Engineer",
                      author="Zain Ul Abidin",
                      subject="CV",
                      creator="Zain Ul Abidin")
frame = Frame(M_L, M_B, CW, H - M_T - M_B, id="main",
              leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id="one", frames=[frame])])
doc.build(story)
print("wrote", OUT, os.path.getsize(OUT) // 1024, "KB")
