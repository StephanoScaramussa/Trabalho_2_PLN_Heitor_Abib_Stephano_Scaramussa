"""Gerador e atualizador do relatório acadêmico em Word (docs/Documentacao.docx).

Este módulo centraliza a criação e formatação padronizada do relatório técnico
do Trabalho Prático 2 da disciplina Tópicos Especiais em Informática II
(COM11081 — CCENS/UFES).
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Sequence

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT_PATH = ROOT_DIR / "docs" / "Documentacao.docx"

COLOR_PRIMARY = RGBColor(0x1B, 0x36, 0x5D)
COLOR_SECONDARY = RGBColor(0x2C, 0x52, 0x82)
COLOR_TEXT = RGBColor(0x1F, 0x29, 0x37)
COLOR_MUTED = RGBColor(0x4B, 0x55, 0x63)

HEX_PRIMARY = "1B365D"
HEX_ZEBRA = "F3F6FA"
HEX_BORDER = "CBD5E1"
HEX_CODE_BG = "F4F6F8"


def _set_cell_shading(cell, fill_hex: str) -> None:
    """Aplica cor de preenchimento a uma célula de tabela."""
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def _set_cell_margins(cell, top: int = 90, bottom: int = 90, left: int = 120, right: int = 120) -> None:
    """Define margens internas (em twips) de uma célula de tabela."""
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for side, value in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")
        tc_mar.append(node)
    tc_pr.append(tc_mar)


def _set_table_borders(table, border_hex: str = HEX_BORDER) -> None:
    """Aplica bordas finas padronizadas a uma tabela."""
    tbl_pr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{border_hex}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{border_hex}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:left w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f"</w:tblBorders>"
    )
    tbl_pr.append(borders)


def _configure_base_styles(doc: Document) -> None:
    """Configura margens da página, tipografia padrão e rodapé numérico."""
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.font.color.rgb = COLOR_TEXT
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(6)


def add_institutional_header(
    doc: Document,
    title: str,
    subtitle: str,
    authors: Sequence[str],
    delivery_date: str,
) -> None:
    """Adiciona o bloco de capa/cabeçalho institucional UFES/CCENS."""
    inst_lines = [
        ("UNIVERSIDADE FEDERAL DO ESPÍRITO SANTO", True, 13, COLOR_PRIMARY),
        ("CENTRO DE CIÊNCIAS EXATAS, NATURAIS E DA SAÚDE – CCENS / UFES", True, 11, COLOR_SECONDARY),
        ("Departamento de Computação", False, 11, COLOR_MUTED),
    ]
    for text, bold, size_pt, color in inst_lines:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(text)
        run.bold = bold
        run.font.name = "Calibri"
        run.font.size = Pt(size_pt)
        run.font.color.rgb = color

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_after = Pt(10)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run(title)
    r_title.bold = True
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(16)
    r_title.font.color.rgb = COLOR_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run(subtitle)
    r_sub.italic = True
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(11.5)
    r_sub.font.color.rgb = COLOR_SECONDARY

    meta_table = doc.add_table(rows=3, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(meta_table)
    meta_rows = [
        ("Disciplina", "Tópicos Especiais em Informática II (COM11081)"),
        ("Autores (Dupla)", " e ".join(authors)),
        ("Data de Entrega", delivery_date),
    ]
    for idx, (label, value) in enumerate(meta_rows):
        row = meta_table.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        _set_cell_shading(c0, HEX_ZEBRA)
        _set_cell_margins(c0)
        _set_cell_margins(c1)

        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.size = Pt(10)
        r0.font.color.rgb = COLOR_PRIMARY

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(value)
        r1.font.size = Pt(10)
        r1.font.color.rgb = COLOR_TEXT

    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_after = Pt(8)


def add_section_heading(doc: Document, text: str) -> None:
    """Adiciona título de seção principal (nível 1)."""
    heading = doc.add_heading(level=1)
    heading.paragraph_format.space_before = Pt(14)
    heading.paragraph_format.space_after = Pt(6)
    heading.paragraph_format.keep_with_next = True
    run = heading.add_run(text)
    run.bold = True
    run.font.name = "Calibri"
    run.font.size = Pt(13.5)
    run.font.color.rgb = COLOR_PRIMARY


def add_subsection_heading(doc: Document, text: str) -> None:
    """Adiciona subtítulo de subseção (nível 2)."""
    heading = doc.add_heading(level=2)
    heading.paragraph_format.space_before = Pt(10)
    heading.paragraph_format.space_after = Pt(4)
    heading.paragraph_format.keep_with_next = True
    run = heading.add_run(text)
    run.bold = True
    run.font.name = "Calibri"
    run.font.size = Pt(11.5)
    run.font.color.rgb = COLOR_SECONDARY


def add_body_paragraph(doc: Document, text: str, italic: bool = False) -> None:
    """Adiciona um parágrafo de corpo de texto padronizado."""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.italic = italic
    run.font.name = "Calibri"
    run.font.size = Pt(11)
    run.font.color.rgb = COLOR_MUTED if italic else COLOR_TEXT


def add_bullet_items(doc: Document, items: Iterable[str]) -> None:
    """Adiciona uma lista com marcadores padronizada."""
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(item)
        run.font.name = "Calibri"
        run.font.size = Pt(10.5)
        run.font.color.rgb = COLOR_TEXT


def add_styled_table(
    doc: Document,
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
) -> None:
    """Cria uma tabela acadêmica estilizada com cabeçalho escuro e linhas zebradas."""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(table)

    hdr_cells = table.rows[0].cells
    for col_idx, header_text in enumerate(headers):
        cell = hdr_cells[col_idx]
        _set_cell_shading(cell, HEX_PRIMARY)
        _set_cell_margins(cell)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(header_text)
        run.bold = True
        run.font.name = "Calibri"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for row_idx, row_values in enumerate(rows):
        row_cells = table.rows[row_idx + 1].cells
        bg_hex = HEX_ZEBRA if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, val in enumerate(row_values):
            cell = row_cells[col_idx]
            _set_cell_shading(cell, bg_hex)
            _set_cell_margins(cell)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            run = p.add_run(str(val))
            run.font.name = "Calibri"
            run.font.size = Pt(9.5)
            run.font.color.rgb = COLOR_TEXT

    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_after = Pt(6)


def add_monospace_block(doc: Document, lines: Sequence[str]) -> None:
    """Adiciona bloco em fonte monoespaçada para exemplos de interação e prompts."""
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(table)
    cell = table.rows[0].cells[0]
    _set_cell_shading(cell, HEX_CODE_BG)
    _set_cell_margins(cell, top=110, bottom=110, left=150, right=150)

    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.1
    run = p.add_run("\n".join(lines))
    run.font.name = "Consolas"
    run.font.size = Pt(9.5)
    run.font.color.rgb = COLOR_TEXT

    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_after = Pt(6)


def build_document(output_path: Path = DEFAULT_OUTPUT_PATH) -> Path:
    """Gera o arquivo docs/Documentacao.docx com a estrutura inicial do relatório."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    _configure_base_styles(doc)

    add_institutional_header(
        doc=doc,
        title="Trabalho Prático 2 — Modelagem Estatística N-Gramas e Extração de Entidades com Modelos Instruct",
        subtitle="Relatório Técnico de Desenvolvimento, Experimentos e Análise de Resultados",
        authors=["Heitor Abib", "Stephano Scaramussa"],
        delivery_date="08/12/2026",
    )

    # 1. Introdução e Objetivos
    add_section_heading(doc, "1. Introdução e Objetivos")
    add_body_paragraph(
        doc,
        "Este relatório documenta as etapas de desenvolvimento, experimentação e análise do Trabalho "
        "Prático 2 da disciplina Tópicos Especiais em Informática II (COM11081), ofertada pelo "
        "Departamento de Computação do CCENS/UFES. O trabalho aborda duas frentes complementares do "
        "Processamento de Linguagem Natural (PLN): a modelagem probabilística clássica baseada em "
        "N-gramas e a extração estruturada de entidades nomeadas jurídicas via Modelos de Linguagem "
        "Grandes (LLMs) ajustados por instruções (Instruct) utilizando few-shot learning.",
    )
    add_bullet_items(
        doc,
        [
            "Parte 1: Evoluir o modelo de N-gramas construído em sala para um modelo de trigramas com "
            "suavização de Laplace, segmentação/tokenização com NLTK, predição das três palavras mais "
            "prováveis e mecanismo de backoff para bigramas.",
            "Parte 2: Avaliar ao menos dois modelos Instruct compatíveis com a Língua Portuguesa em "
            "ambiente GPU (Google Colab) para extrair cinco categorias jurídicas (NUM-PROCESSO, NOME-REU, "
            "PENA-DEFINITIVA-ANOS, PENA-DEFINITIVA-MESES e PENA-DEFINITIVA-DIAS) a partir de decisões "
            "judiciais anotadas, analisando a evolução dos resultados conforme o refinamento dos prompts.",
        ],
    )

    # 2. Parte 1
    add_section_heading(doc, "2. Parte 1 — Modelo de Trigramas com Suavização de Laplace")

    add_subsection_heading(doc, "2.1 Corpus e Pré-processamento")
    add_body_paragraph(
        doc,
        "[Seção preparada para registro da escolha do corpus em Português, estatísticas de sentenças "
        "e tokens, e decisões de pré-processamento com NLTK (segmentação de sentenças, tokenização, "
        "normalização e tratamento de vocabulário/hapax legomena).]",
        italic=True,
    )

    add_subsection_heading(doc, "2.2 Implementação e Backoff")
    add_body_paragraph(
        doc,
        "[Seção preparada para detalhar a formulação do modelo de trigramas com suavização de Laplace, "
        "a nova função de predição Top-3 e a regra de backoff para bigramas quando não houver "
        "previsão no contexto de trigrama.]",
        italic=True,
    )

    add_subsection_heading(doc, "2.3 Testes e Exemplos de Interação")
    add_body_paragraph(
        doc,
        "A saída interativa do preditor seguirá o formato especificado no enunciado, apresentando as "
        "três continuações mais prováveis separadas por barra vertical ou a indicação de ausência de "
        "previsão:",
    )
    add_monospace_block(
        doc,
        [
            "Digite palavras para predição (para finalizar, digite #):",
            "palavra_contexto",
            "candidata1 | candidata2 | candidata3",
            "termo_inexistente",
            "Não há previsão",
        ],
    )

    # 3. Parte 2
    add_section_heading(
        doc,
        "3. Parte 2 — Extração de Entidades com Modelos Instruct e Few-Shot Learning",
    )

    add_subsection_heading(doc, "3.1 Ambiente Colab e Modelos Selecionados")
    add_body_paragraph(
        doc,
        "[Seção preparada para descrever a configuração do ambiente GPU no Google Colab, o conjunto de "
        "decisões judiciais anotadas (Decisoes-Anotadas-Para-Comparacao.xml) e a justificativa da "
        "escolha dos modelos Instruct compatíveis com o Português.]",
        italic=True,
    )

    add_subsection_heading(doc, "3.2 Estratégia e Evolução dos Prompts")
    add_body_paragraph(
        doc,
        "A tabela abaixo servirá para registrar sistematicamente as alterações realizadas entre versões "
        "de prompts few-shot e o impacto qualitativo e quantitativo observado nas extrações:",
    )
    add_styled_table(
        doc,
        headers=["Versão", "Estratégia / Modificações no Prompt", "Exemplos Few-Shot", "Observações"],
        rows=[
            ["v1", "A preencher durante os experimentos da Parte 2", "-", "-"],
            ["v2", "A preencher durante os experimentos da Parte 2", "-", "-"],
        ],
    )

    add_subsection_heading(doc, "3.3 Análise Comparativa dos Resultados")
    add_body_paragraph(
        doc,
        "A tabela estruturada a seguir consolidará as métricas por categoria de entidade extraída para "
        "os modelos avaliados:",
    )
    add_styled_table(
        doc,
        headers=["Entidade", "Modelo 1 (Melhor Prompt)", "Modelo 2 (Melhor Prompt)", "Análise"],
        rows=[
            ["NUM-PROCESSO", "-", "-", "A preencher"],
            ["NOME-REU", "-", "-", "A preencher"],
            ["PENA-DEFINITIVA-ANOS", "-", "-", "A preencher"],
            ["PENA-DEFINITIVA-MESES", "-", "-", "A preencher"],
            ["PENA-DEFINITIVA-DIAS", "-", "-", "A preencher"],
        ],
    )

    # 4. Conclusões e Descobertas
    add_section_heading(doc, "4. Conclusões e Descobertas")
    add_body_paragraph(
        doc,
        "[Seção reservada para a síntese comparativa das descobertas da Parte 1 e da Parte 2, "
        "limitações identificadas e recomendações técnicas após a conclusão dos experimentos.]",
        italic=True,
    )

    doc.save(str(output_path))
    return output_path


if __name__ == "__main__":
    generated = build_document()
    print(f"Relatório gerado com sucesso em: {generated}")
