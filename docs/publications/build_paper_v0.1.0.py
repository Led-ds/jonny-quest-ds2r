#!/usr/bin/env python3
"""
Gerador reproduzível do Artigo Científico do projeto JONNY QUEST DS²R (v0.1.0).
Produz: docs/publications/JONNY_QUEST_DS2R_SCIENTIFIC_PAPER_v0.1.0.pdf
Ferramenta: Python 3 + ReportLab (Platypus + gráficos vetoriais nativos).
"""

from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

OUT_DIR = Path(__file__).resolve().parent
OUT_PDF = OUT_DIR / "JONNY_QUEST_DS2R_SCIENTIFIC_PAPER_v0.1.0.pdf"

# Paleta acadêmica sóbria
NAVY = colors.HexColor("#1B365D")
SLATE = colors.HexColor("#334E68")
ACCENT = colors.HexColor("#2B6CB0")
BG_LIGHT = colors.HexColor("#F4F7FA")
BG_BOX = colors.HexColor("#EDF2F7")
BG_WARN = colors.HexColor("#FFFBEB")
BORDER_GRAY = colors.HexColor("#CBD5E0")
BORDER_WARN = colors.HexColor("#D69E2E")
TEXT_DARK = colors.HexColor("#1A202C")
TEXT_MUTED = colors.HexColor("#4A5568")


def build_styles():
    base = getSampleStyleSheet()
    s = {}
    s["title"] = ParagraphStyle(
        "PaperTitle",
        parent=base["Title"],
        fontName="Helvetica-Bold",
        fontSize=15.5,
        leading=19.5,
        textColor=NAVY,
        alignment=TA_CENTER,
        spaceAfter=6,
    )
    s["subtitle"] = ParagraphStyle(
        "PaperSubtitle",
        parent=base["Normal"],
        fontName="Helvetica-Oblique",
        fontSize=10.5,
        leading=14,
        textColor=SLATE,
        alignment=TA_CENTER,
        spaceAfter=10,
    )
    s["author"] = ParagraphStyle(
        "AuthorLine",
        parent=base["Normal"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=13,
        textColor=TEXT_DARK,
        alignment=TA_CENTER,
        spaceAfter=12,
    )
    s["h1"] = ParagraphStyle(
        "SectionH1",
        parent=base["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=15,
        textColor=NAVY,
        spaceBefore=14,
        spaceAfter=5,
        keepWithNext=True,
    )
    s["h2"] = ParagraphStyle(
        "SectionH2",
        parent=base["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=10.3,
        leading=13.5,
        textColor=SLATE,
        spaceBefore=9,
        spaceAfter=4,
        keepWithNext=True,
    )
    s["body"] = ParagraphStyle(
        "Body",
        parent=base["Normal"],
        fontName="Helvetica",
        fontSize=9.3,
        leading=13.2,
        textColor=TEXT_DARK,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
    )
    s["bullet"] = ParagraphStyle(
        "Bullet",
        parent=s["body"],
        leftIndent=14,
        firstLineIndent=-9,
        spaceAfter=3.5,
    )
    s["abstract"] = ParagraphStyle(
        "Abstract",
        parent=s["body"],
        fontSize=8.8,
        leading=12.4,
        spaceAfter=4,
    )
    s["caption"] = ParagraphStyle(
        "Caption",
        parent=base["Normal"],
        fontName="Helvetica-Oblique",
        fontSize=8.2,
        leading=11,
        textColor=TEXT_MUTED,
        alignment=TA_CENTER,
        spaceBefore=3,
        spaceAfter=9,
    )
    s["eq"] = ParagraphStyle(
        "Equation",
        parent=base["Normal"],
        fontName="Times-Italic",
        fontSize=10.5,
        leading=14,
        textColor=NAVY,
        alignment=TA_CENTER,
        spaceBefore=5,
        spaceAfter=6,
    )
    s["code"] = ParagraphStyle(
        "Code",
        parent=base["Code"],
        fontName="Courier",
        fontSize=7.6,
        leading=10.2,
        textColor=TEXT_DARK,
        alignment=TA_LEFT,
        spaceAfter=3,
    )
    s["th"] = ParagraphStyle(
        "TableHeader",
        parent=base["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.0,
        leading=10.2,
        textColor=colors.white,
        alignment=TA_LEFT,
    )
    s["td"] = ParagraphStyle(
        "TableCell",
        parent=base["Normal"],
        fontName="Helvetica",
        fontSize=7.8,
        leading=10.2,
        textColor=TEXT_DARK,
        alignment=TA_LEFT,
    )
    s["box_title"] = ParagraphStyle(
        "BoxTitle",
        parent=base["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.8,
        leading=11.5,
        textColor=NAVY,
        spaceAfter=3,
    )
    s["ref"] = ParagraphStyle(
        "Reference",
        parent=base["Normal"],
        fontName="Helvetica",
        fontSize=8.1,
        leading=11.0,
        leftIndent=16,
        firstLineIndent=-16,
        textColor=TEXT_DARK,
        spaceAfter=3.5,
    )
    return s


def make_callout(title, paragraphs, styles, bg=BG_BOX, border=ACCENT):
    content = [Paragraph(title, styles["box_title"])] + paragraphs
    tbl = Table([[content]], colWidths=[16.6 * cm])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), bg),
                ("LINEBEFORE", (0, 0), (0, -1), 3.0, border),
                ("BOX", (0, 0), (-1, -1), 0.5, BORDER_GRAY),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return KeepTogether([Spacer(1, 3), tbl, Spacer(1, 6)])


def make_styled_table(headers, rows, col_widths, styles):
    data = [[Paragraph(h, styles["th"]) for h in headers]]
    for row in rows:
        data.append([Paragraph(c, styles["td"]) for c in row])
    tbl = Table(data, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BG_LIGHT]),
                ("GRID", (0, 0), (-1, -1), 0.4, BORDER_GRAY),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return tbl


def draw_arrow(d, x1, y1, x2, y2, color=NAVY):
    d.add(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=1.2))
    # Ponta horizontal ou vertical simples
    if abs(x2 - x1) >= abs(y2 - y1):
        s = 4.5 if x2 > x1 else -4.5
        d.add(Polygon([x2, y2, x2 - s, y2 + 2.6, x2 - s, y2 - 2.6], fillColor=color, strokeColor=color))
    else:
        s = 4.5 if y2 > y1 else -4.5
        d.add(Polygon([x2, y2, x2 - 2.6, y2 - s, x2 + 2.6, y2 - s], fillColor=color, strokeColor=color))


def diagram_layered_architecture():
    """Diagrama vetorial 1: Arquitetura em camadas do ecossistema Hydra21 + DS2R."""
    d = Drawing(470, 175)
    # Caixa 1: Herculoids
    d.add(Rect(10, 108, 130, 56, rx=4, ry=4, fillColor=colors.HexColor("#EBF4FF"), strokeColor=NAVY, strokeWidth=1.1))
    d.add(String(75, 148, "Herculoids-Capture", fontName="Helvetica-Bold", fontSize=8.5, fillColor=NAVY, textAnchor="middle"))
    d.add(String(75, 135, "C++20 | v0.7.0", fontName="Helvetica", fontSize=7.4, fillColor=SLATE, textAnchor="middle"))
    d.add(String(75, 123, "Aquisição I/Q + Replay", fontName="Helvetica", fontSize=7.2, fillColor=TEXT_DARK, textAnchor="middle"))
    d.add(String(75, 113, "SigMF 1.2.0 + capture/1", fontName="Helvetica-Oblique", fontSize=7.0, fillColor=TEXT_MUTED, textAnchor="middle"))

    # Caixa 2: SpaceGhost
    d.add(Rect(170, 108, 130, 56, rx=4, ry=4, fillColor=colors.HexColor("#EBF4FF"), strokeColor=NAVY, strokeWidth=1.1))
    d.add(String(235, 148, "SpaceGhost-Spectrum", fontName="Helvetica-Bold", fontSize=8.5, fillColor=NAVY, textAnchor="middle"))
    d.add(String(235, 135, "Python | v0.1.0", fontName="Helvetica", fontSize=7.4, fillColor=SLATE, textAnchor="middle"))
    d.add(String(235, 123, "DSP Streaming + FFT", fontName="Helvetica", fontSize=7.2, fillColor=TEXT_DARK, textAnchor="middle"))
    d.add(String(235, 113, "analysis/1 + spectrum/v1", fontName="Helvetica-Oblique", fontSize=7.0, fillColor=TEXT_MUTED, textAnchor="middle"))

    # Caixa 3: Impossibles
    d.add(Rect(330, 108, 130, 56, rx=4, ry=4, fillColor=colors.HexColor("#EBF4FF"), strokeColor=NAVY, strokeWidth=1.1))
    d.add(String(395, 148, "Impossibles-Observatory", fontName="Helvetica-Bold", fontSize=8.3, fillColor=NAVY, textAnchor="middle"))
    d.add(String(395, 135, "Java 21 / JavaFX | v0.6.0", fontName="Helvetica", fontSize=7.4, fillColor=SLATE, textAnchor="middle"))
    d.add(String(395, 123, "UI Desktop + SQLite", fontName="Helvetica", fontSize=7.2, fillColor=TEXT_DARK, textAnchor="middle"))
    d.add(String(395, 113, "JobCoordinator (sem shell)", fontName="Helvetica-Oblique", fontSize=7.0, fillColor=TEXT_MUTED, textAnchor="middle"))

    # Setas superiores (contratos de arquivos)
    draw_arrow(d, 140, 136, 170, 136)
    d.add(String(155, 141, "capture/1", fontName="Helvetica", fontSize=6.6, fillColor=SLATE, textAnchor="middle"))
    draw_arrow(d, 300, 136, 330, 136)
    d.add(String(315, 141, "analysis/1", fontName="Helvetica", fontSize=6.6, fillColor=SLATE, textAnchor="middle"))

    # Caixa inferior: JONNY QUEST DS2R (ds2r-core)
    d.add(Rect(55, 14, 360, 62, rx=5, ry=5, fillColor=colors.HexColor("#EDF2F7"), strokeColor=ACCENT, strokeWidth=1.4))
    d.add(String(235, 61, "JONNY QUEST DS²R (ds2r-core — Java 21+ Puro, Zero JavaFX)", fontName="Helvetica-Bold", fontSize=8.8, fillColor=NAVY, textAnchor="middle"))
    d.add(String(235, 47, "Camada de Governança, Catálogo Espectral (HI / OH), 4 Eixos Ortogonais e Sidecars DAG", fontName="Helvetica", fontSize=7.4, fillColor=TEXT_DARK, textAnchor="middle"))
    d.add(String(235, 34, "Contratos F1: spectral-transition.v1 | spectral-profile.v1 | ds2r-sidecar-envelope.v1", fontName="Helvetica-Oblique", fontSize=7.1, fillColor=SLATE, textAnchor="middle"))
    d.add(String(235, 22, "Sem inversão de dependência: Impossibles consome ds2r-core; ds2r-core nunca chama JobCoordinator", fontName="Helvetica-Bold", fontSize=6.9, fillColor=ACCENT, textAnchor="middle"))

    # Seta de consumo (Observatory -> ds2r-core)
    draw_arrow(d, 395, 108, 365, 76, color=ACCENT)
    d.add(String(418, 91, "consome (F3)", fontName="Helvetica", fontSize=6.7, fillColor=ACCENT, textAnchor="middle"))
    # Seta tracejada conceitual (SpaceGhost <-> sidecars)
    draw_arrow(d, 235, 108, 235, 76, color=SLATE)
    d.add(String(274, 91, "sidecars DAG (F3)", fontName="Helvetica", fontSize=6.7, fillColor=SLATE, textAnchor="middle"))
    return d


def diagram_sidecar_dag():
    """Diagrama vetorial 2: Grafo aciclico (DAG) de sidecars imutaveis sem auto-hash."""
    d = Drawing(470, 128)
    # No 1: capture/1
    d.add(Rect(8, 42, 92, 42, rx=4, ry=4, fillColor=colors.HexColor("#F7FAFC"), strokeColor=NAVY, strokeWidth=1.0))
    d.add(String(54, 70, "capture/1", fontName="Helvetica-Bold", fontSize=8.0, fillColor=NAVY, textAnchor="middle"))
    d.add(String(54, 58, "manifest.json", fontName="Helvetica", fontSize=7.2, fillColor=TEXT_DARK, textAnchor="middle"))
    d.add(String(54, 48, "SHA-256 imutável", fontName="Helvetica-Oblique", fontSize=6.8, fillColor=TEXT_MUTED, textAnchor="middle"))

    # No 2: analysis/1 (congelado)
    d.add(Rect(124, 42, 102, 42, rx=4, ry=4, fillColor=colors.HexColor("#EBF4FF"), strokeColor=NAVY, strokeWidth=1.2))
    d.add(String(175, 70, "analysis/1 (congelado)", fontName="Helvetica-Bold", fontSize=7.8, fillColor=NAVY, textAnchor="middle"))
    d.add(String(175, 58, "analysis-manifest.json", fontName="Helvetica", fontSize=7.0, fillColor=TEXT_DARK, textAnchor="middle"))
    d.add(String(175, 48, "additionalProperties:false", fontName="Helvetica-Oblique", fontSize=6.5, fillColor=TEXT_MUTED, textAnchor="middle"))

    # No 3a: profile sidecar
    d.add(Rect(256, 74, 96, 40, rx=4, ry=4, fillColor=colors.HexColor("#EDF2F7"), strokeColor=ACCENT, strokeWidth=1.0))
    d.add(String(304, 101, "sidecar: profile.v1", fontName="Helvetica-Bold", fontSize=7.5, fillColor=NAVY, textAnchor="middle"))
    d.add(String(304, 90, "rev: 1 (append-only)", fontName="Helvetica", fontSize=6.8, fillColor=TEXT_DARK, textAnchor="middle"))
    d.add(String(304, 80, "ref: manifest_sha256", fontName="Helvetica-Oblique", fontSize=6.6, fillColor=SLATE, textAnchor="middle"))

    # No 3b: astrophysics sidecar
    d.add(Rect(256, 14, 96, 40, rx=4, ry=4, fillColor=colors.HexColor("#EDF2F7"), strokeColor=ACCENT, strokeWidth=1.0))
    d.add(String(304, 41, "sidecar: astro.v1", fontName="Helvetica-Bold", fontSize=7.5, fillColor=NAVY, textAnchor="middle"))
    d.add(String(304, 30, "rev: 1 (F4 IERS)", fontName="Helvetica", fontSize=6.8, fillColor=TEXT_DARK, textAnchor="middle"))
    d.add(String(304, 20, "ref: manifest_sha256", fontName="Helvetica-Oblique", fontSize=6.6, fillColor=SLATE, textAnchor="middle"))

    # No 4: evidence_review
    d.add(Rect(376, 42, 88, 44, rx=4, ry=4, fillColor=colors.HexColor("#FFFBEB"), strokeColor=BORDER_WARN, strokeWidth=1.1))
    d.add(String(420, 73, "evidence_review.v1", fontName="Helvetica-Bold", fontSize=7.3, fillColor=NAVY, textAnchor="middle"))
    d.add(String(420, 61, "4 eixos + rev: N", fontName="Helvetica", fontSize=6.9, fillColor=TEXT_DARK, textAnchor="middle"))
    d.add(String(420, 50, "parent_sha256[]", fontName="Helvetica-Oblique", fontSize=6.7, fillColor=SLATE, textAnchor="middle"))

    # Setas unidirecionais (sem ciclos / sem auto-hash)
    draw_arrow(d, 100, 63, 124, 63)
    draw_arrow(d, 226, 72, 256, 92, color=ACCENT)
    draw_arrow(d, 226, 54, 256, 34, color=ACCENT)
    draw_arrow(d, 352, 92, 376, 72, color=ACCENT)
    draw_arrow(d, 352, 34, 376, 54, color=ACCENT)

    d.add(String(235, 3, "Direção estrita de dependência criptográfica (DAG): artefatos-pai nunca referenciam filhos -> zero auto-hash.", fontName="Helvetica-Oblique", fontSize=6.9, fillColor=TEXT_MUTED, textAnchor="middle"))
    return d


def on_page(canvas, doc):
    canvas.saveState()
    w, h = A4
    if doc.page > 1:
        canvas.setFont("Helvetica-Oblique", 7.8)
        canvas.setFillColor(TEXT_MUTED)
        canvas.drawString(2.2 * cm, h - 1.35 * cm, "JONNY QUEST DS²R (Ecossistema Hydra21) — Arquitetura, Governança Científica e Metrologia (v0.1.0)")
        canvas.setStrokeColor(BORDER_GRAY)
        canvas.setLineWidth(0.5)
        canvas.line(2.2 * cm, h - 1.5 * cm, w - 2.2 * cm, h - 1.5 * cm)
    canvas.setFont("Helvetica", 8.0)
    canvas.setFillColor(TEXT_MUTED)
    canvas.drawCentredString(w / 2.0, 1.15 * cm, f"Página {doc.page}")
    canvas.restoreState()


def build_pdf():
    styles = build_styles()
    doc = SimpleDocTemplate(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=2.2 * cm,
        rightMargin=2.2 * cm,
        topMargin=2.0 * cm,
        bottomMargin=1.9 * cm,
        title="Arquitetura, Governança Científica e Metrologia do JONNY QUEST DS²R (Ecossistema Hydra21)",
        author="Alex Soares — Projeto Hydra21",
    )

    story = []

    # ------------------------------------------------------------------
    # CABEÇALHO DO ARTIGO
    # ------------------------------------------------------------------
    story.append(Paragraph(
        "Arquitetura, Governança Científica e Metrologia do JONNY QUEST DS²R:<br/>"
        "Separando Maturidade de Software da Validação Experimental Física na Radioastronomia Amadora de 21 cm",
        styles["title"],
    ))
    story.append(Paragraph(
        "Uma Camada de Coordenação, Proveniência Append-Only e Contratos Verificáveis sobre o Ecossistema Hydra21",
        styles["subtitle"],
    ))
    story.append(Paragraph(
        "<b>Alex Soares</b> (<i>Projeto Hydra21 / Repositório jonny-quest-ds2r</i>)<br/>"
        "Versão Documental e Contratual: <b>v0.1.0</b> &nbsp;|&nbsp; Data: <b>31 de dezembro de 2026</b> &nbsp;|&nbsp; "
        "Estado: <i>Relatório Técnico-Científico de Engenharia (Fase F1 — Sem Alegação de Detecção Física)</i>",
        styles["author"],
    ))
    story.append(HRFlowable(width="100%", thickness=1.0, color=NAVY, spaceAfter=8))

    # RESUMO / ABSTRACT
    story.append(make_callout(
        "Resumo (Abstract) & Palavras-chave",
        [
            Paragraph(
                "<b>Resumo:</b> Sistemas amadores de radioastronomia baseados em SDR (<i>Software-Defined Radio</i>) frequentemente "
                "confundem sucesso operacional de software com validade observacional astronômica, promovendo picos causados por "
                "interferência de radiofrequência (RFI), saturação digital (<i>clipping</i>) ou sinais sintéticos de teste como se fossem "
                "detecções reais da linha de 21 cm do hidrogênio neutro (H I). Este artigo apresenta a arquitetura, a governança científica "
                "e os fundamentos metrológicos do <b>JONNY QUEST DS²R</b> (<i>Deep Space Spectral Research</i>), concebido como camada "
                "superior de coordenação e validação sobre o ecossistema <b>Hydra21</b> — preservando integralmente os três repositórios "
                "existentes (<i>Herculoids-Capture</i> em C++20, <i>SpaceGhost-Spectrum</i> em Python e <i>Impossibles-Observatory</i> em "
                "Java 21/JavaFX). A tese central é a separação rigorosa entre <b>maturidade de engenharia de software/governança</b> e "
                "<b>validação experimental física</b>. Detalhamos a taxonomia epistêmica adotada, o modelo de quatro eixos ortogonais de "
                "evidência científica, envelopes de <i>sidecars</i> imutáveis em grafo acíclico direcionado (DAG) sem auto-hash, a "
                "conciliação metrológica da frequência de repouso de H I (1 420 405 751,768 ± 0,002 Hz) e a implementação inicial do "
                "módulo <b>ds2r-core</b> em Java 21+ puro (validado com 12/12 testes offline). Concluímos registrando com transparência "
                "as ressalvas de governança da Fase F0 e as pendências experimentais reservadas às Fases F4–F7.",
                styles["abstract"],
            ),
            Paragraph(
                "<b>Abstract:</b> Amateur SDR-based radio astronomy platforms often conflate operational software execution with physical "
                "astronomical validity, mistaking RFI, digital clipping, or synthetic test signals for genuine 21 cm neutral hydrogen (H I) "
                "detections. This paper presents the architecture, scientific governance, and metrological foundations of <b>JONNY QUEST DS²R</b> "
                "over the <b>Hydra21</b> ecosystem (<i>Herculoids-Capture</i>, <i>SpaceGhost-Spectrum</i>, and <i>Impossibles-Observatory</i>). "
                "Our central thesis enforces a strict boundary between software/governance maturity and physical experimental validation through "
                "four orthogonal evidence axes, immutable acyclic DAG sidecars without self-hashing, reconciled primary rest frequencies, and "
                "a pure Java 21+ domain core (<i>ds2r-core</i>, 12/12 offline tests passing), while transparently preserving open experimental "
                "gates for phases F4–F7.",
                styles["abstract"],
            ),
            Paragraph(
                "<b>Palavras-chave:</b> Radioastronomia Amadora; Hidrogênio Neutro (H I 21 cm); Arquitetura Poliglota; Proveniência "
                "Científica; Grafo Acíclico Direcionado (DAG); Metrologia Espectral; Governança de Software Científico; Hydra21.",
                styles["abstract"],
            ),
        ],
        styles,
        bg=BG_LIGHT,
        border=NAVY,
    ))

    # ------------------------------------------------------------------
    # SEÇÃO 1 — INTRODUÇÃO E PROBLEMA
    # ------------------------------------------------------------------
    story.append(Paragraph("1. Introdução e Formulação do Problema", styles["h1"]))
    story.append(Paragraph(
        "A popularização de receptores SDR de baixo custo (como dongles baseados em RTL2832U e receptores de 12–16 bits) "
        "ampliou drasticamente o acesso à radioastronomia espectral amadora, em particular à observação passiva da transição "
        "hiperfina de 21 cm do hidrogênio neutro galáctico (H I). Contudo, a facilidade de gerar gráficos de densidade espectral "
        "de potência (PSD) via FFT introduziu um risco epistêmico recorrente: a ausência de barreiras formais entre "
        "<i>execução bem-sucedida de software</i> e <i>evidência astronômica válida</i>.",
        styles["body"],
    ))
    story.append(Paragraph(
        "Em sistemas típicos sem governança formal, quatro falhas estruturais comprometem a reprodutibilidade científica: "
        "(i) mutação silenciosa de dados brutos ou espectros ao aplicar correções Doppler e recalibrações; "
        "(ii) mistura entre modalidade de leitura (por exemplo, reprodução de arquivo I/Q) e origem física do sinal, "
        "permitindo que uma <i>fixture</i> sintética reproduzida pareça uma observação do céu; "
        "(iii) ambiguidade semântica em metadados críticos como <i>center_frequency_hz</i> (confundindo frequência absoluta de RF, "
        "banda base e oscilador local); e "
        "(iv) ausência de separação entre término técnico de um processo, qualidade do sinal (como <i>clipping</i> severo) e "
        "interpretação astrofísica.",
        styles["body"],
    ))
    story.append(Paragraph(
        "O ecossistema <b>Hydra21</b> já havia resolvido a cadeia computacional base em três repositórios especializados e "
        "validados ponta a ponta em ambiente offline (homologações <i>E2E-001</i>, <i>E2E-002</i> e <i>IO-006</i>): "
        "<b>Herculoids-Capture</b> (C++20, aquisição/replay I/Q e SigMF 1.2.0), <b>SpaceGhost-Spectrum</b> (Python, DSP em "
        "streaming e análise estatística) e <b>Impossibles-Observatory</b> (Java 21/JavaFX, visualização desktop e catálogo SQLite). "
        "O <b>JONNY QUEST DS²R</b> surge não para substituir esses projetos, mas para estabelecer uma camada superior de "
        "governança científica, catálogo espectral, proveniência criptográfica <i>append-only</i> e contratos verificáveis.",
        styles["body"],
    ))

    # ------------------------------------------------------------------
    # SEÇÃO 2 — ARQUITETURA EM CAMADAS DO ECOSSISTEMA HYDRA21
    # ------------------------------------------------------------------
    story.append(Paragraph("2. Arquitetura em Camadas do Ecossistema Hydra21", styles["h1"]))
    story.append(Paragraph(
        "A arquitetura poliglota aprovada (<b>ADR-DS2R-005</b> e <b>DEC-DS2R-008 Alt. A</b>) preserva a especialização de cada "
        "linguagem e impõe fronteiras estritas baseadas em contratos de arquivos/diretórios versionados e invocação de processos "
        "sem interpolação de shell (<i>ProcessBuilder</i>). A Figura 1 ilustra as quatro camadas e a direção correta de dependência.",
        styles["body"],
    ))

    story.append(KeepTogether([
        Spacer(1, 3),
        diagram_layered_architecture(),
        Paragraph(
            "Figura 1 — Arquitetura em camadas do ecossistema Hydra21 integrada ao JONNY QUEST DS²R (ds2r-core em Java 21+ puro, sem JavaFX).",
            styles["caption"],
        ),
    ]))

    arch_rows = [
        [
            "<b>Herculoids-Capture</b><br/>(C++20 | v0.7.0)",
            "Aquisição I/Q, replay determinístico, staging atômico, lock exclusivo, SigMF 1.2.0 e manifesto <i>capture/1</i> (SHA-256/512).",
            "Emite <i>cu8</i> e <i>cf32_le</i>; possui adaptador RTL-SDR opcional offline (<i>HERCULOIDS_ENABLE_RTLSDR=OFF</i>).",
        ],
        [
            "<b>SpaceGhost-Spectrum</b><br/>(Python | v0.1.0)",
            "DSP em streaming (Hann periódica, média linear antes de dB), detector <i>robust_baseline_cluster/v1</i>, contratos <i>analysis/1</i> e <i>spectrum/v1</i>.",
            "Validado em 850 realizações sintéticas (<i>SG-003.2.B</i>); aceita hoje apenas <i>cu8</i> e <i>file_iq</i>.",
        ],
        [
            "<b>Impossibles-Observatory</b><br/>(Java 21 / JavaFX | v0.6.0)",
            "Interface científica desktop, catálogo SQLite, comparação lado a lado e orquestração local via <i>JobCoordinator</i>.",
            "Consome <i>ds2r-core</i> em F3; nunca é chamado pelo núcleo DS²R (eliminação da inversão de dependência).",
        ],
        [
            "<b>JONNY QUEST DS²R</b><br/>(<i>ds2r-core</i> | Java 21+ puro)",
            "Catálogo espectral (H I / OH), 4 eixos ortogonais, estados multi-canal (<i>ChannelState</i>) e contratos DAG de <i>sidecars</i>.",
            "Zero JavaFX, zero acoplamento a drivers SDR ou DSP base; 12/12 testes offline aprovados em F1.",
        ],
    ]
    story.append(make_styled_table(
        ["Componente / Stack", "Responsabilidade Central", "Estado Atual e Fronteira"],
        arch_rows,
        [3.8 * cm, 6.7 * cm, 6.1 * cm],
        styles,
    ))
    story.append(Paragraph("Tabela 1 — Matriz de responsabilidades e fronteiras arquiteturais do ecossistema Hydra21 + DS²R.", styles["caption"]))

    story.append(Paragraph("2.1. Os Quatro Princípios do que Não Fazer", styles["h2"]))
    for item in [
        "<b>1. Não presumir capacidade física de hardware:</b> simultaneidade multi-canal, ENOB efetivo e sensibilidade RF exigem declaração verificável (<i>AcquisitionCapability</i>) e homologação em bancada (Gate <i>G-F6</i>).",
        "<b>2. Não apresentar dados sintéticos ou replay como descoberta astronômica:</b> ensaios como <i>SG-003.2</i> e <i>hydra21-e2e-002</i> validam software e contratos, jamais detecção celeste.",
        "<b>3. Não sobrescrever artefatos ou frequências medidas originais:</b> toda transformação, revisão ou reclassificação gera um artefato derivado imutável <i>append-only</i> encadeado por SHA-256.",
        "<b>4. Não inverter dependências nem duplicar camadas existentes:</b> <i>ds2r-core</i> não importa JavaFX, não chama o <i>JobCoordinator</i> do observatório e não reimplementa captura C++ ou FFT Python.",
    ]:
        story.append(Paragraph(f"• {item}", styles["bullet"]))

    # ------------------------------------------------------------------
    # SEÇÃO 3 — GOVERNANÇA CIENTÍFICA E PROVENIÊNCIA APPEND-ONLY
    # ------------------------------------------------------------------
    story.append(Paragraph("3. Governança Científica e Proveniência Append-Only", styles["h1"]))
    story.append(Paragraph(
        "Para evitar ambiguidade entre código já homologado no Hydra21 e propostas em revisão no DS²R, a deliberação "
        "<b>DEC-DS2R-004 (Alt. A)</b> substituiu o rótulo genérico anterior por quatro marcadores epistêmicos obrigatórios "
        "(<i>DOCUMENT_GOVERNANCE.md v0.1.1</i>): <b>Linha de base Hydra21</b> (comportamento comprovado nos 3 projetos irmãos), "
        "<b>Fato científico estabelecido</b> (física/astronomia padrão), <b>Decisão aprovada DS²R</b> (exclusivamente após "
        "deliberação humana e ADR <i>ACCEPTED</i>) e <b>Proposta arquitetural</b> (diretriz ainda em avaliação).",
        styles["body"],
    ))

    story.append(Paragraph("3.1. Os Quatro Eixos Ortogonais de Estado (DEC-DS2R-003 / ADR-DS2R-004)", styles["h2"]))
    story.append(Paragraph(
        "A auditoria técnica da Fase F0 identificou que o campo <i>operational_status</i> implementado em <i>analysis/1</i> "
        "representa saúde técnica do sinal (<i>OK</i>, <i>DEGRADED</i>, <i>FAILED</i>), e não o ciclo de vida do processo "
        "operacional. A deliberação <b>DEC-DS2R-003 (Alt. B)</b> e o <b>ADR-DS2R-004 (ACCEPTED)</b> formalizaram quatro eixos "
        "estritamente ortogonais (Tabela 2), proibindo a fusão de estados distintos em um único <i>enum</i>.",
        styles["body"],
    ))

    axes_rows = [
        ["<b>1. Execução Operacional</b>", "STAGING, COMPLETED, FAILED, CANCELLED", "Indica apenas término técnico do job; COMPLETED nunca implica validade científica."],
        ["<b>2. Saúde Técnica do Sinal</b>", "OK, DEGRADED, FAILED (<i>operational_status</i>)", "Qualidade instrumental/DSP. FAILED ou SEVERE_DIGITAL_CLIPPING força <i>is_scientifically_valid = false</i>."],
        ["<b>3. Resultado Científico</b>", "CANDIDATE, NO_CANDIDATE, INCONCLUSIVE", "NO_CANDIDATE não é falha operacional nem evidência positiva; INCONCLUSIVE bloqueia promoção."],
        ["<b>4. Nível de Evidência</b>", "Signal Detected → Spectral Candidate → Spectral Line Identified → Scientific Interpretation → Validated Result", "Monotônico via revisões <i>append-only</i>; G-SCI-4 e G-SCI-5 permanecem <i>PENDENTE_DE_PROTOCOLO_EXPERIMENTAL</i>."],
    ]
    story.append(make_styled_table(
        ["Eixo Ortogonal", "Domínio de Valores", "Regras de Invariância e Bloqueio"],
        axes_rows,
        [3.6 * cm, 5.4 * cm, 7.6 * cm],
        styles,
    ))
    story.append(Paragraph("Tabela 2 — Os quatro eixos ortogonais formalizados em DEC-DS2R-003 (Alt. B) e implementados em ds2r-core.", styles["caption"]))

    story.append(make_callout(
        "Exemplo Trabalhado 1 — Por que um Job COMPLETED e OK Ainda Pode Ser INCONCLUSIVE ou Bloqueado",
        [
            Paragraph(
                "<i>[Exemplo baseado em teste de software offline e invariantes de domínio]</i> Considere dois cenários reais no ecossistema: "
                "(a) Na sessão sintética <b>hydra21-e2e-002</b> (tom sintético de +2000 Hz em 8 kS/s, 4096 amostras <i>cu8</i>), o pipeline "
                "C++ → Python → Java conclui com <b>Execução = COMPLETED</b>, mas a qualidade técnica detecta <b>SEVERE_DIGITAL_CLIPPING</b> "
                "(<b>Saúde = DEGRADED</b>, <i>is_scientifically_valid = false</i>), classificando o resultado como <b>INCONCLUSIVE</b> e "
                "bloqueando qualquer promoção no Eixo 4. "
                "(b) Mesmo em um cenário hipotético com <b>Execução = COMPLETED</b>, <b>Saúde = OK</b> e <i>is_scientifically_valid = true</i>, "
                "um espectro sem pico acima do limiar resulta em <b>NO_CANDIDATE</b> (evidência negativa preservada, sem promoção), e um "
                "sinal sintético com <b>CANDIDATE</b> continua permanentemente bloqueado de atingir <b>Spectral Line Identified</b> ou "
                "<b>Validated Result</b> astronômico porque <i>physical_origin = synthetic</i>.",
                styles["abstract"],
            ),
        ],
        styles,
    ))

    story.append(Paragraph("3.2. Sidecars Imutáveis em DAG sem Auto-Hash e Proveniência Ortogonal", styles["h2"]))
    story.append(Paragraph(
        "O contrato <i>analysis/1</i> utiliza <i>additionalProperties: false</i> e leitura estrita (<i>FAIL_ON_UNKNOWN_PROPERTIES = true</i> "
        "no <i>AnalysisPackageReader.java</i>). Para estender metadados científicos sem quebrar consumidores existentes nem criar "
        "hashes autorreferenciais, a <b>DEC-DS2R-005 (Alt. C — Híbrida)</b> aprovou envelopes de <i>sidecars</i> imutáveis em "
        "<b>grafo acíclico direcionado (DAG)</b>, reservando um futuro contrato major <i>analysis/2</i> apenas para mudanças "
        "estruturais do núcleo espectral (Figura 2). Simultaneamente, a <b>DEC-DS2R-002 (Alt. B)</b> preservou <i>source_kind</i> "
        "no legado <i>spectrum/v1</i> e exigiu a decomposição ortogonal em <i>ingestion_modality</i>, <i>physical_origin</i> e "
        "<i>ancestry_sha256[]</i> nos envelopes DS²R.",
        styles["body"],
    ))

    story.append(KeepTogether([
        Spacer(1, 3),
        diagram_sidecar_dag(),
        Paragraph(
            "Figura 2 — Grafo acíclico direcionado (DAG) de sidecars imutáveis append-only sobre analysis/1 congelado (DEC-DS2R-005 Alt. C).",
            styles["caption"],
        ),
    ]))

    story.append(make_callout(
        "Exemplo Trabalhado 2 — Rastreamento de Proveniência em DAG para Replay Sintético (ds2r-sidecar-envelope.v1)",
        [
            Paragraph(
                "<i>[Exemplo ilustrativo validado pela suíte ProposedSchemasContractTest]</i> Quando uma fixture sintética "
                "(SHA-256 agregado <font face='Courier'>81c10a85...b5372e</font>) é reproduzida via <i>herculoids-capture replay</i>, "
                "o envelope de sidecar registra separadamente a modalidade de leitura e a origem física real, impedindo promoção indevida:",
                styles["abstract"],
            ),
            Paragraph(
                '"dag_links": { "analysis_id": "hydra21-e2e-002", "analysis_manifest_sha256": "81c10a85...72e", "parent_sidecar_sha256": [] }<br/>'
                '"provenance": { "ingestion_modality": "file_iq", "physical_origin": "synthetic", "ancestry_sha256": ["81c10a85...72e"] }<br/>'
                '"frequency_semantics": { "rf_center_frequency_hz": null, "baseband_center_frequency_hz": 0.0, "lo_frequency_hz": null,<br/>'
                '&nbsp;&nbsp;"null_reasons": { "rf_center_frequency_hz": "not_applicable", "lo_frequency_hz": "not_applicable" } }',
                styles["code"],
            ),
            Paragraph(
                "O envelope proíbe que seu próprio SHA-256 apareça em <i>parent_sidecar_sha256</i> ou iguale "
                "<i>analysis_manifest_sha256</i>, assegurando aciclicidade verificável por teste determinístico.",
                styles["abstract"],
            ),
        ],
        styles,
    ))

    # ------------------------------------------------------------------
    # SEÇÃO 4 — METROLOGIA, REFERENCIAIS E CATÁLOGO ESPECTRAL
    # ------------------------------------------------------------------
    story.append(Paragraph("4. Metrologia, Referenciais e Catálogo Espectral (Fase F1)", styles["h1"]))
    story.append(Paragraph(
        "A auditoria <i>DOC-AUDIT-001</i> (achado <b>AUD-003</b>) identificou uma divergência nominal de cerca de 49 Hz entre "
        "o Documento Mestre original do Hydra21 (<i>RA21-DM-001</i>: 1420,4058 MHz) e a literatura metrológica primária para "
        "a transição hiperfina do hidrogênio neutro (H I, 1 ²S<sub>1/2</sub>, F = 1 → 0). Em cumprimento à deliberação "
        "<b>DEC-DS2R-009 (Alt. B)</b>, o catálogo da Fase F1 (<i>SPECTRAL_TRANSITION_CATALOG_v0.1.0.md v0.1.1</i>) conciliou "
        "o valor canônico único com a medição primária de <b>Hellwig et al. (1970)</b> (NBS/NIST & Harvard, catalogada no "
        "NIST Atomic Spectra Database e Splatalogue): <b>ν<sub>0</sub>(H I) = 1 420 405 751,768 ± 0,002 Hz</b> (1σ = 2 mHz).",
        styles["body"],
    ))

    story.append(make_callout(
        "Exemplo Trabalhado 3 (Cálculo Teórico) — Impacto em Velocidade Radial do Arredondamento de +48,232 Hz",
        [
            Paragraph(
                "Na convenção de velocidade rádio (padrão em radioastronomia espectral de 21 cm), o deslocamento de velocidade radial "
                "associado a um erro sistemático Δν na frequência de repouso ν<sub>0</sub> é dado por:",
                styles["abstract"],
            ),
            Paragraph(
                "Δv = c · (Δν / ν<sub>0</sub>) = 299 792 458 m/s × (48,232 Hz / 1 420 405 751,768 Hz) ≈ +10,18 m/s",
                styles["eq"],
            ),
            Paragraph(
                "Onde Δν = 1 420 405 800,000 − 1 420 405 751,768 = +48,232 Hz. Embora 10,18 m/s seja pequeno frente à largura típica "
                "de linhas galácticas de H I (dezenas de km/s), fixar ν<sub>0</sub> com rastreabilidade primária elimina vieses "
                "evitáveis de zero-point em comparações multi-época e validações de deriva Doppler.",
                styles["abstract"],
            ),
        ],
        styles,
    ))

    cat_rows = [
        ["<b>HI-1420</b>", "H I (21 cm)", "1 ²S<sub>1/2</sub>, F=1→0", "1 420 405 751,768", "0,002 (2 mHz)", "Hellwig et al. (1970); NIST/Splatalogue", "Primária (F1–F6)"],
        ["<b>OH-1612</b>", "OH (18 cm)", "²Π<sub>3/2</sub>, J=3/2, F=1→2", "1 612 231 000,0", "200,0 (0,2 kHz)", "NIST Lovas / Splatalogue / NRAO-CASA", "Estudo futuro (F7)"],
        ["<b>OH-1665</b>", "OH (18 cm)", "²Π<sub>3/2</sub>, J=3/2, F=1→1", "1 665 401 800,0", "200,0 (0,2 kHz)", "NIST Lovas / Splatalogue / NRAO-CASA", "Estudo futuro (F7)"],
        ["<b>OH-1667</b>", "OH (18 cm)", "²Π<sub>3/2</sub>, J=3/2, F=2→2", "1 667 359 000,0", "200,0 (0,2 kHz)", "NIST Lovas / Splatalogue / NRAO-CASA", "Estudo futuro (F7)"],
        ["<b>OH-1720</b>", "OH (18 cm)", "²Π<sub>3/2</sub>, J=3/2, F=2→1", "1 720 530 000,0", "200,0 (0,2 kHz)", "NIST Lovas / Splatalogue / NRAO-CASA", "Estudo futuro (F7)"],
    ]
    story.append(make_styled_table(
        ["ID", "Espécie", "Transição", "ν<sub>0</sub> (Hz)", "σ(ν<sub>0</sub>) (Hz)", "Fonte Primária", "Escopo"],
        cat_rows,
        [1.7 * cm, 1.8 * cm, 2.7 * cm, 2.6 * cm, 1.9 * cm, 3.8 * cm, 2.1 * cm],
        styles,
    ))
    story.append(Paragraph(
        "Tabela 3 — Catálogo inicial F1 de transições espectrais. As quatro linhas OH são referências nominais para estudo de orçamento de enlace em F7, sem alegação de viabilidade física em bancada.",
        styles["caption"],
    ))

    story.append(Paragraph("4.1. Semântica Explícita de Frequências e Valores Nulos (DEC-DS2R-007.A)", styles["h2"]))
    story.append(Paragraph(
        "Para resolver a sobrecarga semântica de um único campo <i>center_frequency_hz</i> (achado <b>AUD-002</b>), as extensões "
        "DS²R separam explicitamente três grandezas físicas distintas: <i>rf_center_frequency_hz</i> (frequência absoluta de RF, "
        "estritamente > 0 quando conhecida), <i>baseband_center_frequency_hz</i> (referência em banda base digital, onde 0,0 Hz "
        "é fisicamente válido) e <i>lo_frequency_hz</i> (oscilador local quando aplicável, > 0). Todo valor <i>null</i> deve ser "
        "qualificado por <i>null_reasons</i> em um dos quatro valores controlados: <i>unknown</i>, <i>not_applicable</i>, "
        "<i>not_provided</i> ou <i>unavailable</i>. A composição multiplicativa de redshifts (1 + z<sub>total</sub>) = Π(1 + z<sub>i</sub>) "
        "é preservada como álgebra padrão, mas sua operacionalização entre referenciais (<i>TOPO → BARY/LSRK</i>) permanece "
        "condicionada à validação empírica offline na Fase F4 (<b>DEC-DS2R-006</b>).",
        styles["body"],
    ))

    # ------------------------------------------------------------------
    # SEÇÃO 5 — CONTRATOS, DS2R-CORE E VERIFICAÇÃO
    # ------------------------------------------------------------------
    story.append(Paragraph("5. Contratos, Implementação Inicial (ds2r-core) e Verificação", styles["h1"]))
    story.append(Paragraph(
        "Seguindo <b>DEC-DS2R-008 (Alt. A)</b> e <b>ADR-DS2R-005 (ACCEPTED)</b>, o módulo <b>ds2r-core</b> foi inicializado "
        "como biblioteca Java 21+ pura (Maven, sem nenhuma dependência de JavaFX em runtime e sem qualquer chamada ao "
        "<i>JobCoordinator</i> do <i>Impossibles-Observatory</i>). O núcleo contém quatro tipos imutáveis de domínio sob "
        "<font face='Courier'>com.hydra21.ds2r.core.domain</font>: <i>SpectralTransition</i>, <i>SpectralProfile</i>, "
        "<i>ChannelState</i> (os 6 estados obrigatórios do <b>ADR-DS2R-003</b>) e <i>ScientificEvidence</i> (impondo por construção "
        "os 4 eixos ortogonais, revisão <i>append-only</i> com hash pai e bloqueio automático para <i>is_scientifically_valid=false</i>, "
        "<i>INCONCLUSIVE</i>, <i>NO_CANDIDATE</i>, origem <i>SYNTHETIC</i> e gates experimentais <i>G-SCI-4/5</i>).",
        styles["body"],
    ))
    story.append(Paragraph(
        "Em paralelo, foram criados três JSON Schemas Draft 2020-12 em <font face='Courier'>schemas/proposed/</font> "
        "(<i>spectral-transition.v1</i>, <i>spectral-profile.v1</i> e <i>ds2r-sidecar-envelope.v1</i>), todos com "
        "<i>additionalProperties: false</i>. A verificação offline via <font face='Courier'>mvn -o -f ds2r-core/pom.xml test</font> "
        "resultou em <b>12/12 PASS (0 falhas, 0 erros)</b>: 5 testes de invariantes de domínio "
        "(<i>Ds2rCoreDomainInvariantsTest</i>) e 7 testes de contrato cobrindo casos válidos, inválidos, campos obrigatórios, "
        "semântica de <i>null</i> e detecção de ciclos/auto-hash no DAG (<i>ProposedSchemasContractTest</i>).",
        styles["body"],
    ))

    story.append(Paragraph("5.1. Divergências Mapeadas e Plano de Integração com Repositórios Irmãos", styles["h2"]))
    integ_rows = [
        ["<b>Suporte a <i>cf32_le</i></b>", "<i>herculoids-capture</i> emite; <i>spaceGhost-spectrum</i> aceita só <i>cu8</i>.", "<b>F3</b> — decodificador streaming aditivo em Python (sem confundir float32 com aumento de ENOB)."],
        ["<b>Assimetria <i>center_frequency_hz = 0.0</i></b>", "<i>spectrum/v1</i> exige &gt; 0; <i>capture/1</i> e <i>analysis/1</i> aceitam ≥ 0.", "<b>F1/F3</b> — contratos legados preservados; campos RF/LO/banda base vivem nos sidecars DS²R."],
        ["<b>Sidecars DAG sobre <i>analysis/1</i></b>", "<i>analysis/1</i> usa <i>additionalProperties: false</i> e leitura estrita.", "<b>F3</b> — <i>impossibles-observatory</i> consome <i>ds2r-core</i> para ler sidecars sem alterar <i>analysis/1</i>."],
        ["<b>Modalidade <i>source_kind=\"rtlsdr\"</i></b>", "<i>herculoids-capture</i> emite; <i>spaceGhost</i> e <i>impossibles</i> rejeitam.", "<b>F6</b> — habilitação coordenada + migration SQLite separando <i>ingestion_modality</i> de <i>physical_origin</i>."],
    ]
    story.append(make_styled_table(
        ["Divergência Confirmada", "Estado Atual nos Projetos Irmãos", "Sequência Planejada (Sem Alterações em F1)"],
        integ_rows,
        [3.8 * cm, 5.7 * cm, 7.1 * cm],
        styles,
    ))
    story.append(Paragraph("Tabela 4 — Resumo do plano de integração (SIBLING_INTEGRATION_PLAN_v0.1.0.md); repositórios irmãos permanecem intocados em F1.", styles["caption"]))

    # ------------------------------------------------------------------
    # SEÇÃO 6 — LIMITAÇÕES, RESSALVAS E TRABALHO FUTURO (F4–F7)
    # ------------------------------------------------------------------
    story.append(Paragraph("6. Limitações, Ressalvas de Governança e Trabalho Futuro (F4–F7)", styles["h1"]))
    story.append(Paragraph(
        "A credibilidade de um sistema científico depende tanto do que ele declara provado quanto da transparência sobre o que "
        "permanece em aberto. Nesta linha de base, registram-se explicitamente três categorias de limitações:",
        styles["body"],
    ))

    story.append(make_callout(
        "Registro Honesto de Ressalvas da Fase F0 e Pendências Experimentais (F4–F7)",
        [
            Paragraph(
                "• <b>Paridade histórica de F0 (DEC-DS2R-001):</b> os textos integrais <i>verbatim</i> dos pareceres de Claude "
                "(incluindo <i>CLAUDE-AIC-2026-007..020</i>) e Gemini não foram recuperados no workspace. O estado "
                "<b>SUBMISSION_PARITY = EVIDÊNCIA INSUFICIENTE</b> e<br/><b>SOURCE_REPORTS_STATUS = "
                "REFERENCED_IN_PROJECT_HISTORY_NOT_ARCHIVED_AS_VERBATIM_FILES</b><br/>permanecem preservados sem reconstrução. "
                "A rodada complementar do Gemini sobre <i>ADR-DS2R-008.md</i> foi registrada como exceção obrigatória antes de F6 "
                "(sem comprovar retroativamente a paridade original).",
                styles["abstract"],
            ),
            Paragraph(
                "• <b>Status real dos 8 ADRs:</b> <b>5 ACCEPTED</b> (<i>ADR-DS2R-002, 003, 004, 005, 007</i> em "
                "<font face='Courier'>docs/adr/accepted/</font>, com propostas congeladas preservadas em <font face='Courier'>proposed/</font>) "
                "e <b>3 explicitamente mantidos em PROPOSED</b>: <i>ADR-DS2R-001</i> (composição/testes relativísticos), "
                "<i>ADR-DS2R-006</i> (validação offline Astropy/IERS em F4) e <i>ADR-DS2R-008</i> (revisão Gemini + bancada F6).",
                styles["abstract"],
            ),
            Paragraph(
                "• <b>Pendências experimentais abertas (F4–F7):</b> (i) validação numérica e operação 100% offline de "
                "<i>Astropy.SpectralCoord</i> com tabelas IERS versionadas (<b>F4 / DEC-DS2R-006</b>); "
                "(ii) congelamento de <i>SG-003.2</i> (16 kHz, N=256, M=32) como regressão de software e criação de novo protocolo "
                "DSP para perfis galácticos largos de H I em bandas ≥ 2 MHz (<b>F5 / DEC-DS2R-010</b>); "
                "(iii) orçamento quantitativo pela equação do radiômetro (<i>T</i><sub>sys</sub>, linearidade, polarização, "
                "estabilidade LO, RFI) e fechamento experimental dos gates <b>G-SCI-4</b>, <b>G-SCI-5</b> e <b>G-F6</b> "
                "(mantidos em <b>PENDENTE_DE_PROTOCOLO_EXPERIMENTAL</b>) para a 1ª campanha física de H I em <b>F6</b>, "
                "com linhas OH reservadas a estudo futuro em <b>F7</b> (<b>DEC-DS2R-011</b>).",
                styles["abstract"],
            ),
        ],
        styles,
        bg=BG_WARN,
        border=BORDER_WARN,
    ))

    # ------------------------------------------------------------------
    # SEÇÃO 7 — CONCLUSÃO E REFERÊNCIAS
    # ------------------------------------------------------------------
    story.append(Paragraph("7. Conclusão", styles["h1"]))
    story.append(Paragraph(
        "O JONNY QUEST DS²R demonstra que rigor científico em radioastronomia amadora começa antes da antena e do receptor SDR: "
        "começa na arquitetura de contratos, na imutabilidade criptográfica da proveniência e na disciplina epistêmica de nunca "
        "promover resultados sintéticos, degradados ou inconclusivos a descobertas astronômicas. Com as 12 deliberações de F0 "
        "formalizadas, 5 ADRs estruturais aceitos, 3 ADRs experimentais honestamente mantidos em <i>PROPOSED</i>, o catálogo "
        "espectral conciliado com fontes primárias e o módulo <i>ds2r-core</i> em Java 21+ puro validado offline (12/12 testes), "
        "o ecossistema Hydra21 dispõe de uma fundação auditável e reproduzível para avançar com segurança às fases de coordenação "
        "multi-canal (F2), integração controlada (F3) e validação astrofísica/instrumental (F4–F7).",
        styles["body"],
    ))

    story.append(Paragraph("8. Referências Primárias e Artefatos do Repositório", styles["h1"]))
    refs = [
        "[1] Hellwig, H., Vessot, R. F. C., Levine, M. W., Zitzewitz, P. W., Allan, D. W., & Glaze, D. J. (1970). <i>Measurement of the Unperturbed Hydrogen Hyperfine Transition Frequency</i>. IEEE Transactions on Instrumentation and Measurement, IM-19(4), 200–209. (ν<sub>0</sub>(H I) = 1 420 405 751,768 ± 0,002 Hz).",
        "[2] NIST Atomic Spectra Database (ASD) & NIST Recommended Rest Frequencies for Observed Interstellar Molecular Microwave Transitions (Lovas Catalog) / Splatalogue / NRAO-CASA. Transições Λ-doublet de OH em 18 cm (1612,2310; 1665,4018; 1667,3590; 1720,5300 MHz ± 0,0002 MHz).",
        "[3] SigMF — Signal Metadata Format Specification v1.2.0. Base contratual de aquisição I/Q em <i>herculoids-capture</i> (contrato <i>capture/1</i>).",
        "[4] Projeto Hydra21 — Documentos internos de <i>jonny-quest-ds2r</i> (branch <i>main</i>, commits <font face='Courier'>570d138</font>, <font face='Courier'>87ac15f</font>, <font face='Courier'>bbde0ff</font>): "
        "<i>MASTER_DOCUMENT.md v0.1.1</i> (SHA-256 <font face='Courier'>642efac1...67ac1</font>; snapshot v0.1.0 <font face='Courier'>a78395ef...ea35e</font>); "
        "<i>COUNCIL_DELIBERATION_001.md v0.1.6</i> (SHA-256 <font face='Courier'>6e52c279...3b1df</font>); "
        "<i>VALIDATION_GATES.md v0.1.1</i> (SHA-256 <font face='Courier'>dd80c81c...bee72</font>); "
        "<i>SCIENTIFIC_VALIDATION.md v0.1.1</i> (SHA-256 <font face='Courier'>1d2cab89...1ce42</font>); "
        "<i>SPECTRAL_TRANSITION_CATALOG_v0.1.0.md v0.1.1</i> (SHA-256 <font face='Courier'>bc7c01b6...4d9f3</font>); "
        "<i>SIBLING_INTEGRATION_PLAN_v0.1.0.md</i> (SHA-256 <font face='Courier'>37838c88...772d6</font>); "
        "<i>ds2r-core</i> (<i>Ds2rCoreDomainInvariantsTest</i> + <i>ProposedSchemasContractTest</i>, 12/12 PASS offline).",
    ]
    for r in refs:
        story.append(Paragraph(r, styles["ref"]))

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print(f"PDF gerado com sucesso: {OUT_PDF} ({OUT_PDF.stat().st_size} bytes)")


if __name__ == "__main__":
    build_pdf()
