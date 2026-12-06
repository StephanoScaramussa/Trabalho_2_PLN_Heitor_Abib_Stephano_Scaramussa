"""Gerador e atualizador do relatório acadêmico em Word (docs/Documentacao.docx).

Este módulo centraliza a criação e formatação padronizada do relatório técnico
do Trabalho Prático 2 da disciplina Tópicos Especiais em Informática II
(COM11081 — CCENS/UFES), utilizando exclusivamente fonte Arial, texto em preto
e estrutura limpa sem tabelas desnecessárias.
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

FONT_NAME = "Arial"
COLOR_BLACK = RGBColor(0x00, 0x00, 0x00)
HEX_BORDER = "9CA3AF"


def _apply_arial_black(style_or_run, size_pt: float | None = None, bold: bool | None = None, italic: bool | None = None) -> None:
    """Força fonte Arial e cor preta (#000000) em estilos ou runs."""
    font = style_or_run.font
    font.name = FONT_NAME
    font.color.rgb = COLOR_BLACK
    if size_pt is not None:
        font.size = Pt(size_pt)
    if bold is not None:
        font.bold = bold
    if italic is not None:
        font.italic = italic

    r_pr = style_or_run._element.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        r_fonts.set(qn(attr), FONT_NAME)


def _set_cell_margins(cell, top: int = 80, bottom: int = 80, left: int = 120, right: int = 120) -> None:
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
    """Aplica bordas simples em preto e branco para tabelas estritamente necessárias."""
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


def _enable_update_fields_on_open(doc: Document) -> None:
    """Sinaliza ao Word para atualizar campos (como o Sumário) ao abrir o arquivo."""
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        update_fields = OxmlElement("w:updateFields")
        update_fields.set(qn("w:val"), "true")
        settings.append(update_fields)


def _configure_base_styles(doc: Document) -> None:
    """Configura margens da página e garante Arial + texto preto nos estilos base."""
    _enable_update_fields_on_open(doc)
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

    normal = doc.styles["Normal"]
    _apply_arial_black(normal, size_pt=11)
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(6)

    for style_name, size_pt in (("Heading 1", 13), ("Heading 2", 11.5), ("List Bullet", 11)):
        if style_name in doc.styles:
            style = doc.styles[style_name]
            _apply_arial_black(style, size_pt=size_pt)


def add_table_of_contents(doc: Document, entries: Sequence[tuple[int, str]]) -> None:
    """Adiciona um Sumário (campo TOC do Word + itens visíveis em Arial preto)."""
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(10)
    p_title.paragraph_format.space_after = Pt(6)
    p_title.paragraph_format.keep_with_next = True
    r_title = p_title.add_run("Sumário")
    _apply_arial_black(r_title, size_pt=13, bold=True)

    if not entries:
        return

    for idx, (level, label) in enumerate(entries):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3 if level == 1 else 2)
        p.paragraph_format.line_spacing = 1.15
        if level == 2:
            p.paragraph_format.left_indent = Cm(0.75)

        if idx == 0:
            r_begin = p.add_run()
            _apply_arial_black(r_begin, size_pt=10.5)
            fld_begin = OxmlElement("w:fldChar")
            fld_begin.set(qn("w:fldCharType"), "begin")
            r_begin._r.append(fld_begin)

            r_instr = p.add_run()
            _apply_arial_black(r_instr, size_pt=10.5)
            instr_text = OxmlElement("w:instrText")
            instr_text.set(qn("xml:space"), "preserve")
            instr_text.text = ' TOC \\o "1-2" \\h \\z \\u '
            r_instr._r.append(instr_text)

            r_sep = p.add_run()
            _apply_arial_black(r_sep, size_pt=10.5)
            fld_sep = OxmlElement("w:fldChar")
            fld_sep.set(qn("w:fldCharType"), "separate")
            r_sep._r.append(fld_sep)

        r_entry = p.add_run(label)
        _apply_arial_black(r_entry, size_pt=10.5, bold=(level == 1))

        if idx == len(entries) - 1:
            r_end = p.add_run()
            _apply_arial_black(r_end, size_pt=10.5)
            fld_end = OxmlElement("w:fldChar")
            fld_end.set(qn("w:fldCharType"), "end")
            r_end._r.append(fld_end)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_after = Pt(8)


def add_institutional_header(
    doc: Document,
    title: str,
    subtitle: str,
    authors: Sequence[str],
    delivery_date: str,
) -> None:
    """Adiciona o bloco de capa/cabeçalho institucional UFES/CCENS sem tabelas."""
    inst_lines = [
        ("UNIVERSIDADE FEDERAL DO ESPÍRITO SANTO", True, 12.5),
        ("CENTRO DE CIÊNCIAS EXATAS, NATURAIS E DA SAÚDE – CCENS / UFES", True, 11),
        ("Departamento de Computação", False, 11),
    ]
    for text, bold, size_pt in inst_lines:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(text)
        _apply_arial_black(run, size_pt=size_pt, bold=bold)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_after = Pt(8)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run(title)
    _apply_arial_black(r_title, size_pt=15, bold=True)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(12)
    r_sub = p_sub.add_run(subtitle)
    _apply_arial_black(r_sub, size_pt=11, italic=True)

    meta_lines = [
        ("Disciplina: ", "Tópicos Especiais em Informática II (COM11081)"),
        ("Autores (Dupla): ", " e ".join(authors)),
        ("Data de Entrega: ", delivery_date),
    ]
    for label, value in meta_lines:
        p_meta = doc.add_paragraph()
        p_meta.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_meta.paragraph_format.space_after = Pt(2)
        r_label = p_meta.add_run(label)
        _apply_arial_black(r_label, size_pt=10.5, bold=True)
        r_val = p_meta.add_run(value)
        _apply_arial_black(r_val, size_pt=10.5, bold=False)

    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_after = Pt(8)


def add_section_heading(doc: Document, text: str) -> None:
    """Adiciona título de seção principal (nível 1) em Arial preto."""
    heading = doc.add_heading(level=1)
    heading.paragraph_format.space_before = Pt(14)
    heading.paragraph_format.space_after = Pt(6)
    heading.paragraph_format.keep_with_next = True
    run = heading.add_run(text)
    _apply_arial_black(run, size_pt=13, bold=True)


def add_subsection_heading(doc: Document, text: str) -> None:
    """Adiciona subtítulo de subseção (nível 2) em Arial preto."""
    heading = doc.add_heading(level=2)
    heading.paragraph_format.space_before = Pt(10)
    heading.paragraph_format.space_after = Pt(4)
    heading.paragraph_format.keep_with_next = True
    run = heading.add_run(text)
    _apply_arial_black(run, size_pt=11.5, bold=True)


def add_body_paragraph(doc: Document, text: str, italic: bool = False) -> None:
    """Adiciona um parágrafo de corpo de texto padronizado em Arial preto."""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    _apply_arial_black(run, size_pt=11, italic=italic)


def add_bullet_items(doc: Document, items: Iterable[str]) -> None:
    """Adiciona uma lista com marcadores padronizada em Arial preto."""
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(item)
        _apply_arial_black(run, size_pt=10.5)


def add_example_block(doc: Document, lines: Sequence[str]) -> None:
    """Adiciona bloco recuado de exemplo/interação em Arial preto sem tabela."""
    for idx, line in enumerate(lines):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(1.0)
        p.paragraph_format.line_spacing = 1.1
        p.paragraph_format.space_after = Pt(6 if idx == len(lines) - 1 else 1.5)
        run = p.add_run(line)
        _apply_arial_black(run, size_pt=10)


def add_styled_table(
    doc: Document,
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
) -> None:
    """Cria tabela em preto e branco (Arial) apenas para métricas densas indispensáveis."""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(table)

    hdr_cells = table.rows[0].cells
    for col_idx, header_text in enumerate(headers):
        cell = hdr_cells[col_idx]
        _set_cell_margins(cell)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(header_text)
        _apply_arial_black(run, size_pt=9.5, bold=True)

    for row_idx, row_values in enumerate(rows):
        row_cells = table.rows[row_idx + 1].cells
        for col_idx, val in enumerate(row_values):
            cell = row_cells[col_idx]
            _set_cell_margins(cell)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            run = p.add_run(str(val))
            _apply_arial_black(run, size_pt=9.5, bold=False)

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

    # Sumário antes da Introdução
    add_table_of_contents(
        doc,
        entries=[
            (1, "Introdução e Objetivos"),
            (1, "Parte 1 — Modelo de Trigramas com Suavização de Laplace"),
            (2, "Corpus e Pré-processamento"),
            (2, "Implementação e Backoff"),
            (2, "Testes e Exemplos de Interação"),
            (1, "Parte 2 — Extração de Entidades com Modelos Instruct e Few-Shot Learning"),
            (2, "Ambiente Colab e Modelos Selecionados"),
            (2, "Estratégia e Evolução dos Prompts"),
            (2, "Análise Comparativa dos Resultados"),
            (1, "Conclusões e Descobertas"),
            (1, "Referências"),
        ],
    )

    # Introdução e Objetivos
    add_section_heading(doc, "Introdução e Objetivos")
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

    # Parte 1
    add_section_heading(doc, "Parte 1 — Modelo de Trigramas com Suavização de Laplace")

    add_subsection_heading(doc, "Corpus e Pré-processamento")
    add_body_paragraph(
        doc,
        "Para a construção do corpus de treino em Língua Portuguesa, foi selecionado o conjunto de dados "
        "ASSIN 2 (Avaliação de Similaridade Semântica e Inferência Textual — Real et al., 2020), "
        "disponibilizado publicamente pelo núcleo NILC no Hugging Face "
        "(https://huggingface.co/datasets/nilc-nlp/assin2). O dataset "
        "reúne sentenças naturais e sintaticamente diretas em Português do Brasil, característica "
        "favorável para avaliar a qualidade estatística das previsões em modelos de N-gramas.",
    )
    add_body_paragraph(
        doc,
        "As três divisões oficiais do conjunto (train, validation e test) foram consolidadas em um "
        "arquivo único em formato CSV com codificação UTF-8 (assin2.csv), mantido na mesma pasta "
        "dos notebooks e carregado diretamente em notebooks/N_gramas.ipynb com resolução portável "
        "de caminho (mesma pasta do notebook, pasta notebooks/, pasta data/raw/ e ambiente Google "
        "Colab). A inspeção inicial confirmou a integridade completa dos registros (zero valores "
        "nulos) e os seguintes números:",
    )
    add_bullet_items(
        doc,
        [
            "Volume total: 9.448 pares de sentenças distribuídos em treino (6.500 pares), validação "
            "(500 pares) e teste (2.448 pares).",
            "Atributos preservados: split, sentence_pair_id, premise, hypothesis, relatedness_score "
            "(similaridade semântica contínua de 1,0 a 5,0, média global de 3,853), "
            "entailment_judgment (0 ou 1) e entailment_label (NONE e ENTAILMENT, balanceados com "
            "4.724 exemplos cada).",
            "Estatísticas textuais das colunas premise e hypothesis: 18.896 ocorrências de sentenças "
            "ao todo, correspondendo a 6.508 sentenças únicas e aproximadamente 62.716 palavras brutas "
            "(considerando separação simples por espaços sobre as sentenças únicas).",
        ],
    )
    add_body_paragraph(
        doc,
        "O pipeline de pré-processamento implementado em notebooks/N_gramas.ipynb utilizou a "
        "biblioteca NLTK (recursos punkt e punkt_tab para Português) aliado a normalização lexical "
        "voltada à predição da próxima palavra:",
    )
    add_bullet_items(
        doc,
        [
            "Segmentação de sentenças com nltk.sent_tokenize(..., language='portuguese'), gerando "
            "6.508 sentenças segmentadas.",
            "Tokenização com nltk.word_tokenize(..., language='portuguese'), conversão para "
            "minúsculas e filtragem por expressão regular para manter apenas palavras válidas em "
            "Português (preservando acentuação e hífens internos) e remover pontuações e números "
            "isolados.",
            "Adição dos marcadores de início (<s> <s>) e fim (</s>) de sentença, permitindo "
            "computar trigramas desde o início da frase.",
            "Divisão em 80% para treino (5.206 sentenças; 65.994 tokens incluindo marcadores) e "
            "20% para teste (1.302 sentenças).",
            "Tratamento de hapax legomena no treino: 649 palavras com ocorrência única foram "
            "substituídas pelo token <DES>, resultando em um vocabulário final de |V| = 1.791 "
            "tokens.",
        ],
    )

    add_subsection_heading(doc, "Implementação e Backoff")
    add_body_paragraph(
        doc,
        "Evoluindo o notebook construído em sala, o modelo contabiliza unigramas (1.791 distintos), "
        "bigramas (9.535 distintos) e trigramas (19.085 distintos) no conjunto de treino, mantendo "
        "dicionários auxiliares de palavras candidatas por contexto para consulta imediata.",
    )
    add_body_paragraph(
        doc,
        "As probabilidades condicionais utilizam suavização de Laplace (add-one smoothing), evitando "
        "probabilidades nulas para sequências não observadas:",
    )
    add_bullet_items(
        doc,
        [
            "Bigrama: P(w2 | w1) = (C(w1, w2) + 1) / (C(w1) + |V|)",
            "Trigrama: P(w3 | w1, w2) = (C(w1, w2, w3) + 1) / (C(w1, w2) + |V|)",
        ],
    )
    add_body_paragraph(
        doc,
        "A nova função de predição prever_proximas(contexto, top_k=3) normaliza a entrada, descarta "
        "tokens especiais (<s>, </s> e <DES>) das candidatas e aplica o backoff em três etapas: "
        "(1) havendo ao menos duas palavras de contexto e trigramas observados para (w1, w2), "
        "ordena as candidatas pela probabilidade de trigrama e retorna até as 3 mais prováveis "
        "separadas por ' | '; (2) não havendo previsão por trigrama (ou com apenas uma palavra de "
        "contexto), recorre ao modelo de bigrama usando a última palavra; (3) se ainda assim não "
        "houver previsão, retorna 'Não há previsão'.",
    )

    add_subsection_heading(doc, "Testes e Exemplos de Interação")
    add_body_paragraph(
        doc,
        "Foram executados testes unitários cobrindo trigrama, backoff para bigrama e ausência de "
        "previsão, além de uma avaliação quantitativa sobre as 1.302 sentenças de teste (9.729 "
        "posições avaliadas a partir da terceira palavra de cada frase):",
    )
    add_bullet_items(
        doc,
        [
            "Acurácia Top-1: 42,40% (4.125 acertos em 9.729 posições).",
            "Acurácia Top-3: 60,35% (5.871 posições em que a palavra real apareceu entre as 3 sugestões).",
            "Distribuição por origem: 89,95% atendidas por trigrama (8.751), 8,24% por backoff para "
            "bigrama (802) e apenas 1,81% sem previsão (176), comprovando o ganho de cobertura "
            "proporcionado pelo backoff.",
        ],
    )
    add_body_paragraph(
        doc,
        "Exemplo real de execução do loop interativo no formato especificado no enunciado "
        "(acumulando o histórico das palavras digitadas até o comando '#'):",
    )
    add_example_block(
        doc,
        [
            "Digite palavras para predição (para finalizar, digite #):",
            "Um",
            "homem | cachorro | menino",
            "homem",
            "está | e | de",
            "está",
            "tocando | cortando | andando",
            "tocando",
            "um | o | violão",
            "astronauta",
            "Não há previsão",
            "está",
            "sendo | tocando | correndo",
            "qwertyxyz",
            "Não há previsão",
            "#",
        ],
    )

    # Parte 2
    add_section_heading(
        doc,
        "Parte 2 — Extração de Entidades com Modelos Instruct e Few-Shot Learning",
    )

    add_subsection_heading(doc, "Ambiente Colab e Modelos Selecionados")
    add_body_paragraph(
        doc,
        "Os experimentos da Parte 2 foram estruturados no notebook notebooks/Parte2_Instruct_FewShot.ipynb "
        "para execução em ambiente Google Colab com acelerador GPU T4 (15 GB de VRAM), utilizando "
        "carregamento em precisão reduzida (float16) e liberação explícita de memória de vídeo "
        "(coleta de lixo e torch.cuda.empty_cache()) entre a avaliação de cada modelo.",
    )
    add_body_paragraph(
        doc,
        "Como conjunto de avaliação, utilizou-se o arquivo final_anotado.txt produzido no Trabalho 1, "
        "contendo 12 decisões judiciais anotadas com as cinco categorias exigidas: NUM-PROCESSO "
        "(67 ocorrências), NOME-REU (139 ocorrências), PENA-DEFINITIVA-ANOS (18 ocorrências), "
        "PENA-DEFINITIVA-MESES (13 ocorrências) e PENA-DEFINITIVA-DIAS (7 ocorrências). Como as "
        "sentenças variam entre 7,8 mil e 51,9 mil caracteres, aplicou-se um recorte determinístico "
        "sem vazamento de rótulos combinando o cabeçalho inicial (1.800 caracteres, onde constam "
        "processo e réus) e o trecho final da dosimetria/dispositivo (3.800 caracteres, garantindo "
        "100% de cobertura das penas definitivas anotadas) para respeitar a janela de contexto dos "
        "modelos compactos.",
    )
    add_body_paragraph(
        doc,
        "Foram selecionados três modelos de linguagem do tipo Instruct de acesso aberto no Hugging Face, "
        "cobrindo diferentes escalas de parâmetros (0,5B a 2,3B) e famílias arquiteturais:",
    )
    add_bullet_items(
        doc,
        [
            "Polygl0t/Tucano2-qwen-0.5B-Instruct (https://huggingface.co/Polygl0t/Tucano2-qwen-0.5B-Instruct): "
            "modelo compacto (~0,5 bilhão de parâmetros) adaptado para a Língua Portuguesa, citado "
            "como referência no enunciado.",
            "unsloth/Llama-3.2-1B-Instruct (https://huggingface.co/unsloth/Llama-3.2-1B-Instruct): "
            "modelo multilíngue da família Llama 3.2 (~1 bilhão de parâmetros) ajustado para "
            "seguimento de instruções.",
            "microsoft/Aion-1.0-Instruct-2.3B (https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B): "
            "modelo Instruct de porte intermediário (~2,3 bilhões de parâmetros), permitindo avaliar "
            "o ganho de capacidade de extração estruturada em comparação aos modelos menores.",
        ],
    )

    add_subsection_heading(doc, "Estratégia e Evolução dos Prompts")
    add_body_paragraph(
        doc,
        "Para avaliar o impacto do refinamento de instruções na qualidade da extração via few-shot "
        "learning (utilizando exemplos sintéticos para evitar vazamento com as decisões de teste), "
        "foram elaboradas três versões progressivas de prompt com saída padronizada em JSON:",
    )
    add_bullet_items(
        doc,
        [
            "v1_simples (1-shot básico): instrução curta solicitando as cinco entidades em JSON "
            "acompanhada de um único exemplo de condenação.",
            "v2_json_estrito (2-shot estruturado): impõe formato JSON estrito sem texto adicional, "
            "define todas as chaves como listas de strings (usando lista vazia [] quando ausentes) "
            "e inclui um exemplo de condenação e um exemplo de absolvição sem pena definitiva.",
            "v3_juridico_detalhado (3-shot com regras de desambiguação): acrescenta diretrizes "
            "explícitas de domínio penal para diferenciar pena definitiva de pena-base, pena "
            "provisória e dias-multa, distinguir réus de vítimas e magistrados, e padronizar "
            "valores de pena apenas em algarismos.",
        ],
    )

    add_subsection_heading(doc, "Análise Comparativa dos Resultados")
    add_body_paragraph(
        doc,
        "[Seção preparada para registrar as métricas quantitativas (Taxa de JSON válido, Precisão, "
        "Recall e F1-Score por entidade, Micro-F1 e Macro-F1) obtidas na execução dos três modelos "
        "Instruct sobre as versões v1, v2 e v3 em GPU T4 no Google Colab, bem como a análise "
        "comparativa da evolução das extrações.]",
        italic=True,
    )

    # Conclusões e Descobertas
    add_section_heading(doc, "Conclusões e Descobertas")
    add_body_paragraph(
        doc,
        "[Seção reservada para a síntese comparativa das descobertas da Parte 1 e da Parte 2, "
        "limitações identificadas e recomendações técnicas após a conclusão dos experimentos em GPU.]",
        italic=True,
    )

    # Referências
    add_section_heading(doc, "Referências")
    add_bullet_items(
        doc,
        [
            "REAL, Livy et al. ASSIN 2: Avaliação de Similaridade Semântica e Inferência Textual "
            "(NILC/USP). Disponível em: https://huggingface.co/datasets/nilc-nlp/assin2.",
            "POLYGL0T. Tucano2-qwen-0.5B-Instruct. Hugging Face Model Hub. Disponível em: "
            "https://huggingface.co/Polygl0t/Tucano2-qwen-0.5B-Instruct.",
            "UNSLOTH / META. Llama-3.2-1B-Instruct. Hugging Face Model Hub. Disponível em: "
            "https://huggingface.co/unsloth/Llama-3.2-1B-Instruct.",
            "MICROSOFT. Aion-1.0-Instruct-2.3B. Hugging Face Model Hub. Disponível em: "
            "https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B.",
        ],
    )

    doc.save(str(output_path))
    return output_path


if __name__ == "__main__":
    generated = build_document()
    print(f"Relatório gerado com sucesso em: {generated}")
