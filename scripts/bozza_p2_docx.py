# -*- coding: utf-8 -*-
"""Versione Word della bozza del paragrafo su P2.

Uso: python -I scripts/bozza_p2_docx.py
Legge BOZZA_P2_sezione_4.3.md e scrive BOZZA_P2_sezione_4.3.docx. GENERATO: si modifica il
Markdown, non il Word. Riusa lo stesso rendering di scripts/sintesi_docx.py, cosi' i due
documenti che arrivano al coautore hanno lo stesso aspetto.
"""
import importlib.util
import io
import os

from docx import Document
from docx.shared import Cm, Pt

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
MD = os.path.join(RADICE, 'BOZZA_P2_sezione_4.3.md')
OUT = os.path.join(RADICE, 'BOZZA_P2_sezione_4.3.docx')
MARCA = '\u00a7CIT\u00a7'


def _sintesi():
    """Importa scripts/sintesi_docx.py per percorso: con python -I la cartella non e' in sys.path."""
    spec = importlib.util.spec_from_file_location('sintesi_docx',
                                                  os.path.join(QUI, 'sintesi_docx.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    s = _sintesi()
    righe = [(MARCA + r[2:] if r.startswith('> ') else ('' if r.strip() == '>' else r))
             for r in io.open(MD, encoding='utf-8').read().split('\n')]
    doc = Document()
    s.stili(doc)
    sez = doc.sections[0]
    sez.page_width, sez.page_height = Cm(21), Cm(29.7)
    sez.left_margin = sez.right_margin = Cm(2.2)
    sez.top_margin = sez.bottom_margin = Cm(2)

    primo = True
    for b in s.blocchi(righe):
        tipo = b[0]
        if tipo == 'tabella':
            s.tabella_md(doc, b[1])
        elif tipo == 'titolo':
            liv = b[1]
            if primo:
                p = doc.add_paragraph(style='Title')
                primo = False
            else:
                p = doc.add_paragraph(style='Heading %d' % min(liv - 1, 3) if liv > 1 else 'Title')
            s.testo(p, b[2])
        elif tipo == 'punto':
            p = doc.add_paragraph(style='List Bullet 2' if b[1] else 'List Bullet')
            s.testo(p, b[2])
        elif tipo == 'numero':
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            p.paragraph_format.first_line_indent = Cm(-0.6)
            s.testo(p, b[2])
        elif tipo == 'par':
            p = doc.add_paragraph()
            t = b[2]
            if t.startswith(MARCA):
                t = t.replace(MARCA, '')
                p.paragraph_format.left_indent = Cm(0.8)
                p.paragraph_format.space_before = Pt(6)
                p.paragraph_format.space_after = Pt(6)
            s.testo(p, t)
    piede = doc.sections[0].footer.paragraphs[0]
    r = piede.add_run('Bozza del §4.3 (P2) · generata da scripts/bozza_p2_docx.py dal Markdown '
                      'BOZZA_P2_sezione_4.3.md: si modifica il Markdown, non questo file')
    r.font.size = Pt(7.5)
    doc.save(OUT)
    print('->', OUT)


if __name__ == '__main__':
    main()
