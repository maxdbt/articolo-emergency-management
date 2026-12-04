# -*- coding: utf-8 -*-
"""Versione Word della sintesi esecutiva completa.

Uso: python -I scripts/sintesi_docx.py
Legge SINTESI_esecutiva_completa.md (il testo, fino all'allegato) e TABELLA_comuni.csv (la tabella)
e scrive SINTESI_esecutiva_completa.docx. GENERATO: si modifica il Markdown o i dati, non il Word.
La tabella per comune va in una sezione orizzontale, perche' ha 15 colonne.
"""
import csv
import io
import os
import re

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(RADICE, 'SINTESI_esecutiva_completa.md')
CSV = os.path.join(RADICE, 'TABELLA_comuni.csv')
OUT = os.path.join(RADICE, 'SINTESI_esecutiva_completa.docx')
FONT = 'Calibri'
BLU = RGBColor(0x1F, 0x3A, 0x5F)

INLINE = re.compile(r'(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)')


def ombreggia(cella, colore):
    tcPr = cella._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), colore)
    tcPr.append(shd)


def testo(par, s, size=None, bold=False):
    """Aggiunge s al paragrafo, interpretando **grassetto**, *corsivo* e `codice`."""
    for pezzo in INLINE.split(s):
        if not pezzo:
            continue
        if pezzo.startswith('**'):
            r = par.add_run(pezzo[2:-2])
            r.bold = True
        elif pezzo.startswith('`'):
            r = par.add_run(pezzo[1:-1])
            r.font.name = 'Consolas'
        elif pezzo.startswith('*') and len(pezzo) > 2:
            r = par.add_run(pezzo[1:-1])
            r.italic = True
        else:
            r = par.add_run(pezzo)
        if bold:
            r.bold = True
        if size:
            r.font.size = Pt(size)


def blocchi(righe):
    """Raggruppa le righe del Markdown in blocchi: (tipo, livello, testo) oppure ('tabella', righe)."""
    out = []
    tab = []
    for raw in righe + ['']:
        riga = raw.rstrip('\n')
        if riga.strip().startswith('|'):
            tab.append(riga.strip())
            continue
        if tab:
            out.append(('tabella', tab))
            tab = []
        s = riga.strip()
        if not s or s == '---':
            out.append(('vuoto', 0, ''))
            continue
        rientro = len(riga) - len(riga.lstrip(' '))
        m = re.match(r'^(#{1,4})\s+(.*)$', s)
        if m:
            out.append(('titolo', len(m.group(1)), m.group(2)))
            continue
        m = re.match(r'^-\s+(.*)$', s)
        if m:
            out.append(('punto', 1 if rientro >= 2 else 0, m.group(1)))
            continue
        m = re.match(r'^(\d+)\.\s+(.*)$', s)
        if m:
            out.append(('numero', 0, m.group(1) + '. ' + m.group(2)))
            continue
        # riga di continuazione: si unisce al blocco precedente se e' testo
        if out and out[-1][0] in ('par', 'punto', 'numero') and rientro >= 0 and out[-1][0] != 'vuoto':
            t, l, x = out[-1]
            if t == 'par' or rientro >= 2:
                out[-1] = (t, l, x + ' ' + s)
                continue
        out.append(('par', 0, s))
    return out


def stili(doc):
    st = doc.styles['Normal']
    st.font.name = FONT
    st.font.size = Pt(10.5)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
    for nome, size in (('Title', 22), ('Heading 1', 16), ('Heading 2', 13), ('Heading 3', 11.5)):
        s = doc.styles[nome]
        s.font.name = FONT
        s.font.size = Pt(size)
        s.font.color.rgb = BLU
        s.font.bold = True
        s.paragraph_format.space_before = Pt(12)
        s.paragraph_format.space_after = Pt(6)
        s.paragraph_format.keep_with_next = True


def tabella_md(doc, righe):
    celle = [[c.strip() for c in r.strip('|').split('|')] for r in righe
             if not re.match(r'^\|[\s:|-]+\|$', r)]
    n = max(len(r) for r in celle)
    t = doc.add_table(rows=0, cols=n)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, r in enumerate(celle):
        cells = t.add_row().cells
        for j in range(n):
            p = cells[j].paragraphs[0]
            testo(p, r[j] if j < len(r) else '', size=9, bold=(i == 0))
            if i == 0:
                ombreggia(cells[j], 'D9E2F3')
    doc.add_paragraph()


COLONNE = [('comune', 'Comune', 2.3), ('piano', 'Piano', 2.3), ('anno_piano', 'Anno', 1.0),
           ('prima_dopo_decreto', 'Pre/post', 1.1), ('pdf_testo_leggibile', 'PDF leggibili', 1.3),
           ('pdf_taggati', 'PDF taggati', 1.2), ('coinvolgimento', 'Coinv.', 1.0),
           ('impegno_inclusivo', 'Imp.', 0.8), ('inclusione_media', 'Inclusione', 1.3),
           ('inclusione_su', 'su', 0.7), ('obiettivi_procedura', 'Ob. ≥2', 1.0),
           ('formati_nel_piano', 'Formati nel piano', 2.6), ('materiali', 'Materiali', 1.4),
           ('materiali_propri', 'Propri', 1.0), ('materiali_altri_enti', 'Altri enti', 1.1),
           ('formati_materiali', 'Formati nei materiali', 2.1)]


def tabella_comuni(doc):
    righe = list(csv.DictReader(io.open(CSV, encoding='utf-8-sig'), delimiter=';'))
    t = doc.add_table(rows=1, cols=len(COLONNE))
    t.style = 'Table Grid'
    t.autofit = False
    intest = t.rows[0]
    # l'intestazione si ripete a ogni pagina
    trPr = intest._tr.get_or_add_trPr()
    h = OxmlElement('w:tblHeader')
    h.set(qn('w:val'), 'true')
    trPr.append(h)
    for j, (_, nome, w) in enumerate(COLONNE):
        c = intest.cells[j]
        c.width = Cm(w)
        testo(c.paragraphs[0], nome, size=7.5, bold=True)
        ombreggia(c, 'D9E2F3')
    regione = None
    for x in righe:
        if x['regione'] != regione:
            regione = x['regione']
            r = t.add_row()
            m = r.cells[0].merge(r.cells[-1])
            testo(m.paragraphs[0], regione, size=8, bold=True)
            ombreggia(m, 'EDEDED')
        cells = t.add_row().cells
        for j, (k, _, w) in enumerate(COLONNE):
            cells[j].width = Cm(w)
            p = cells[j].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            testo(p, x[k], size=7.5, bold=(k == 'comune'))


def main():
    righe = io.open(MD, encoding='utf-8').read().split('\n')
    fine = next(i for i, r in enumerate(righe) if r.startswith('## Allegato'))
    doc = Document()
    stili(doc)
    sez = doc.sections[0]
    sez.page_width, sez.page_height = Cm(21), Cm(29.7)
    for lato in ('left_margin', 'right_margin'):
        setattr(sez, lato, Cm(2.2))
    sez.top_margin = sez.bottom_margin = Cm(2)

    primo = True
    for b in blocchi(righe[:fine]):
        tipo = b[0]
        if tipo == 'tabella':
            tabella_md(doc, b[1])
        elif tipo == 'titolo':
            liv, s = b[1], b[2]
            if primo:
                p = doc.add_paragraph(style='Title')
                testo(p, s)
                primo = False
            else:
                p = doc.add_paragraph(style='Heading %d' % min(liv - 1, 3) if liv > 1 else 'Title')
                testo(p, s)
        elif tipo == 'punto':
            p = doc.add_paragraph(style='List Bullet 2' if b[1] else 'List Bullet')
            testo(p, b[2])
        elif tipo == 'numero':
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            p.paragraph_format.first_line_indent = Cm(-0.6)
            testo(p, b[2])
        elif tipo == 'par':
            p = doc.add_paragraph()
            testo(p, b[2])

    # Allegato: sezione orizzontale
    nuova = doc.add_section()
    nuova.orientation = WD_ORIENT.LANDSCAPE
    nuova.page_width, nuova.page_height = Cm(29.7), Cm(21)
    nuova.left_margin = nuova.right_margin = Cm(1.2)
    nuova.top_margin = nuova.bottom_margin = Cm(1.5)
    p = doc.add_paragraph(style='Heading 1')
    testo(p, 'Allegato: la tabella per comune')
    leg_ini = next(i for i, r in enumerate(righe) if r.startswith('Legenda:'))
    leg = []
    for r in righe[leg_ini:]:
        if r.startswith('| comune'):
            break
        leg.append(r)
    for b in blocchi(leg):
        if b[0] == 'punto':
            p = doc.add_paragraph(style='List Bullet')
            testo(p, b[2], size=8.5)
        elif b[0] == 'par':
            p = doc.add_paragraph()
            testo(p, b[2], size=8.5)
    tabella_comuni(doc)
    # il piede della seconda sezione e' collegato al primo: si scrive una volta sola
    for s in doc.sections[:1]:
        piede = s.footer.paragraphs[0]
        piede.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = piede.add_run('Sintesi esecutiva: inclusione delle persone con disabilità nei piani di '
                          'emergenza dei 109 capoluoghi · documento generato da scripts/sintesi_docx.py')
        r.font.size = Pt(7.5)
        r.font.color.rgb = RGBColor(0x7F, 0x7F, 0x7F)
    doc.save(OUT)
    print('->', OUT)


if __name__ == '__main__':
    main()
