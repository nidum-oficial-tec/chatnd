# -*- coding: utf-8 -*-
"""
Prova da tabela em PDF e DOCX (gerador 2.9.1).

CASO 30/11/2026: o agente mandou a tabela como {"colunas": [...], "linhas": [[...]]}.
O PDF so entendia lista de listas e imprimiu o dict como texto numa celula so,
cortado na margem direita. O DOCX nem lia 'tabela'. Este teste cobre:
  1. os formatos aceitos (lista de listas, {colunas, linhas}, registros);
  2. o alias 'titulo' -> 'heading';
  3. o PDF sem o repr do dict e com o texto das celulas inteiro (quebra de linha);
  4. o DOCX com a tabela de verdade (w:tbl) e as celulas.

USO: python _nidum_tools/teste_tabela_documento.py
     (PDF verificado com PyMuPDF se instalado; sem ele, so a parte 1, 2 e 4)
     Com SALVAR_EM=<pasta>, grava os arquivos gerados para inspecao visual.
"""

import asyncio
import io
import os
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gerador_de_arquivos_nidum as G  # noqa: E402

falhas = []
CAPTURA = {}


def check(nome, cond):
    print(("  OK   " if cond else "  FALHOU  ") + nome)
    if not cond:
        falhas.append(nome)


async def _falso_salvar(data, nome, ct, uid):
    CAPTURA["ultimo"] = data
    return "[ok](/x)"


G._salvar_e_linkar = _falso_salvar

_BRAND = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "backend", "open_webui", "static", "brand")
if os.path.isdir(_BRAND):
    G._brand_dir = lambda: _BRAND


def rodar(coro):
    CAPTURA.pop("ultimo", None)
    asyncio.run(coro)
    return CAPTURA.get("ultimo", b"")


LONGO = ("Tres automacoes encadeadas dependem de uma pessoa so para rodar, e "
         "qualquer ausencia para a esteira inteira por dias")

# O formato exato do caso de 30/11 (dict com colunas/linhas, sem heading).
SECOES_CASO = [
    {"titulo": "Mapa dos gargalos",
     "tabela": {"colunas": ["#", "Gargalo", "Sintoma principal", "Automatizar?"],
                "linhas": [["1", "Esteira do gemeo digital", LONGO, "SIM - alta"],
                           ["2", "Aprovacao de medicao", "Retrabalho", "Parcial"]]}},
    {"heading": "Decisao",
     "tabela": [["Processo", "Decisao", "Por que"],
                ["Etapas do gemeo digital", "SIM - alta", "Processo repetitivo"]]},
]


def main():
    print("== 1. formatos de tabela ==")
    esperado = [["A", "B"], ["a1", "b1"]]
    check("lista de listas passa intacta",
          G._normalizar_tabela([["A", "B"], ["a1", "b1"]]) == esperado)
    check("{colunas, linhas} vira cabecalho + linhas",
          G._normalizar_tabela({"colunas": ["A", "B"], "linhas": [["a1", "b1"]]}) == esperado)
    check("{cabecalhos, linhas} (o formato da planilha) tambem",
          G._normalizar_tabela({"cabecalhos": ["A", "B"], "linhas": [["a1", "b1"]]}) == esperado)
    check("lista de registros vira cabecalho pelas chaves",
          G._normalizar_tabela([{"A": "a1", "B": "b1"}]) == esperado)
    check("string JSON e aceita",
          G._normalizar_tabela('{"colunas": ["A", "B"], "linhas": [["a1", "b1"]]}') == esperado)
    check("linha curta e completada (tabela retangular)",
          G._normalizar_tabela([["A", "B", "C"], ["a1"]]) == [["A", "B", "C"], ["a1", "", ""]])
    check("numero e None viram texto limpo",
          G._normalizar_tabela([["n", "x"], [3.0, None]]) == [["n", "x"], ["3", ""]])
    check("tabela vazia ou ilegivel vira []",
          G._normalizar_tabela({"colunas": []}) == [] and G._normalizar_tabela("") == [])

    print("\n== 2. alias de titulo ==")
    secs = G._normalizar_secoes([{"titulo": "T"}, {"heading": "H", "titulo": "x"}])
    check("'titulo' vira heading", secs[0].get("heading") == "T")
    check("heading presente nao e sobrescrito", secs[1].get("heading") == "H")

    T = G.Tools()
    salvar = os.environ.get("SALVAR_EM")

    print("\n== 3. PDF ==")
    import copy
    pdf = rodar(T.gerar_pdf("Gargalos", copy.deepcopy(SECOES_CASO)))
    check("PDF gerado", pdf[:4] == b"%PDF")
    if salvar:
        open(os.path.join(salvar, "teste_tabela.pdf"), "wb").write(pdf)
    try:
        import fitz
    except ImportError:
        fitz = None
        print("  (PyMuPDF ausente - texto do PDF nao verificado)")
    if fitz:
        doc = fitz.open(stream=pdf, filetype="pdf")
        texto = " ".join(" ".join(p.get_text().split()) for p in doc)
        check("sem o repr do dict ('colunas':)", "'colunas'" not in texto)
        check("titulo vindo de 'titulo' aparece", "Mapa dos gargalos" in texto)
        check("celula longa sai INTEIRA (quebrou linha)", LONGO in texto)
        check("cabecalho da 2a tabela aparece", "Por que" in texto)
        larg = doc[0].rect.width
        fora = [b for p in doc for b in p.get_text("blocks") if b[2] > larg - 1]
        check("nenhum bloco passa da margem direita", not fora)

    print("\n== 4. DOCX ==")
    docx = rodar(T.gerar_docx("Gargalos", copy.deepcopy(SECOES_CASO)))
    if salvar:
        open(os.path.join(salvar, "teste_tabela.docx"), "wb").write(docx)
    xml = zipfile.ZipFile(io.BytesIO(docx)).read("word/document.xml").decode("utf-8")
    check("DOCX tem tabela (w:tbl) - eram 0", xml.count("<w:tbl>") == 2)
    check("celula longa no DOCX", LONGO in xml)
    check("titulo vindo de 'titulo' no DOCX", "Mapa dos gargalos" in xml)

    print("\n%d falha(s)" % len(falhas))
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
