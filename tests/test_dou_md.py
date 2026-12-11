import re
from pathlib import Path

from dou_md import converter, fonte, inventario, progresso

FIX = Path(__file__).parent / "fixtures"


def test_converte_materia():
    rel, md = converter.converter_article((FIX / "exemplo.xml").read_bytes())
    assert rel.as_posix() == "2026/11/27/secao-1/98765432-portaria-mf-no-123-de-26-de-novembro-de-2026.md"
    assert md.startswith('---\nid: "dou:12345678"\nfonte: "dou"\ncategoria: "ato"\ntipo: "Portaria"')
    assert 'id_xml: "12345678"' in md and 'data: "2026-11-27"' in md
    assert 'data_publicacao: "2026-11-27"' in md
    assert "O **MINISTRO DE ESTADO DA FAZENDA**" in md
    assert "| A | R$ 10,00 |" in md


def test_converter_origem(tmp_path):
    ok, falhas, datas = converter.converter_origem(FIX / "exemplo.xml", tmp_path)
    assert (ok, falhas, datas) == (1, 0, ["2026-11-27"])


def test_extrair_zips():
    html = '''<a href="/documents/49035712/0/S01082026.zip/abc?version=1.0">Seção 1</a>
              <a href='https://www.in.gov.br/documents/1/S02082026.zip'>2</a>
              <a href="/documents/1/S01082026.zip/abc?version=1.0">dup</a>
              <a href="/outro.pdf">pdf</a>'''
    itens = fonte.extrair_zips(html, fonte.url_listagem(2026, 8))
    assert [(i["arquivo"], i["secao"]) for i in itens] == [("S01082026.zip", "S01"), ("S02082026.zip", "S02")]
    assert itens[0]["url"].startswith("https://www.in.gov.br/documents/49035712/")


def test_url_listagem():
    assert fonte.url_listagem(2026, 3) == fonte.URL_BASE + "?ano=2026&mes=Mar%C3%A7o"


def test_inventario_e_progresso(tmp_path):
    linhas = {}
    itens = [{"arquivo": "S01082026.zip", "secao": "S01", "url": "u1", "bytes": 10},
             {"arquivo": "S02082026.zip", "secao": "S02", "url": "u2", "bytes": 20}]
    assert inventario.registrar_mapeamento(linhas, 2026, 8, itens) == 2
    linhas[(2026, 8, "S01", "S01082026.zip")].update(status="migrado", materias=8590)
    csv = tmp_path / "inv.csv"
    inventario.salvar(linhas, csv)
    linhas = inventario.carregar(csv)
    # o .zip mudou de tamanho na fonte: volta a pendente
    itens[0]["bytes"] = 11
    inventario.registrar_mapeamento(linhas, 2026, 8, itens)
    assert linhas[(2026, 8, "S01", "S01082026.zip")]["status"] == "mapeado"
    linhas[(2026, 8, "S01", "S01082026.zip")]["status"] = "migrado"
    out = tmp_path / "PROGRESS.md"
    progresso.gerar(linhas, out)
    texto = out.read_text()
    assert "**50.0%**" in texto
    assert "| Agosto | 50% | 1 / 2 | S01 | S02 | 8.590 |" in texto


def test_inlabs_extrai_arquivos_do_dia():
    from datetime import date
    from dou_md import inlabs
    html = ('<a href="index.php?p=2026-07-01&dl=2026-07-01-DO1.zip">DO1</a>'
            '<a href="index.php?p=2026-07-01&amp;dl=2026-07-01-DO3E.zip">DO3E</a>'
            '<a href="index.php?p=2026-07-01&dl=2026-07-01-DO1.zip">repetido</a>'
            '<a href="index.php?p=2026-07-01&dl=2026-07-01-DO1.pdf">pdf</a>')
    itens = inlabs.extrair_arquivos(html, date(2026, 7, 1))
    assert [i["arquivo"] for i in itens] == ["2026-07-01-DO1.zip", "2026-07-01-DO3E.zip"]
    assert itens[1]["secao"] == "DO3E"
    assert itens[0]["url"] == "https://inlabs.in.gov.br/index.php?p=2026-07-01&dl=2026-07-01-DO1.zip"


def test_inventario_guarda_um_arquivo_por_dia(tmp_path):
    from dou_md import __main__ as cli
    from dou_md import inventario, progresso
    linhas = {}
    itens = [{"arquivo": f"2026-07-0{d}-DO1.zip", "secao": "DO1", "url": f"u{d}"} for d in (1, 2, 3)]
    assert inventario.registrar_mapeamento(linhas, 2026, 7, itens) == 3
    inventario.salvar(linhas, tmp_path / "inv.csv")
    assert len(inventario.carregar(tmp_path / "inv.csv")) == 3
    progresso.gerar(linhas, tmp_path / "P.md")
    assert "DO1 (3)" in (tmp_path / "P.md").read_text(encoding="utf-8")
    assert cli._nome_asset(2026, 7, "DO1", "2026-07-02-DO1.zip") == "dou-2026-07-02-DO1.zip"
    assert cli._nome_asset(2026, 7, "S01", "S01072026.zip") == "dou-2026-07-S01.zip"


def test_partes_com_mesmo_id_materia_nao_se_sobrescrevem(tmp_path):
    xml = (Path(__file__).parent / "fixtures" / "exemplo.xml").read_bytes()
    pasta = tmp_path / "xml"; pasta.mkdir()
    (pasta / "a.xml").write_bytes(xml)
    (pasta / "b.xml").write_bytes(re.sub(rb'\bid="[^"]+"', b'id="999"', xml, count=1))
    ok, falhas, _ = converter.converter_origem(pasta, tmp_path / "md")
    assert (ok, falhas) == (2, 0)
    assert len(list((tmp_path / "md").rglob("*.md"))) == 2


def test_normalizar_formato_antigo(tmp_path):
    from dou_md.normalizar import normalizar
    antigo = (
        '---\nid: "52505115"\nid_materia: "24712173"\ntitulo: "Portaria MPO 536"\ntipo: "Portaria"\n'
        'secao: "DO1E"\ndata_publicacao: "2026-12-03"\nedicao: "227-C"\npagina: "60"\n'
        'orgao: "Ministério do Planejamento e Orçamento/Gabinete do Ministro"\nurl_pdf: "http://x"\n'
        'fonte: "Imprensa Nacional - Diário Oficial da União"\n---\n# Portaria — DOU 03/12/2026\n'
    )
    arq = tmp_path / "2026" / "12" / "03" / "secao-1-extra" / "24712173-portaria.md"
    arq.parent.mkdir(parents=True)
    arq.write_text(antigo, encoding="utf-8")
    assert normalizar(tmp_path) == (1, 1)
    novo = arq.read_text(encoding="utf-8")
    assert novo.startswith('---\nid: "dou:52505115"\nfonte: "dou"\ncategoria: "ato"\ntipo: "Portaria"')
    assert 'id_xml: "52505115"' in novo and 'data: "2026-12-03"' in novo and 'url: "http://x"' in novo
    assert novo.endswith("---\n# Portaria — DOU 03/12/2026\n")
    assert normalizar(tmp_path) == (1, 0)


def test_partes_com_mesmo_nome_usam_id_xml(tmp_path):
    xml = (FIX / "exemplo.xml").read_bytes()
    pasta = tmp_path / "xml"
    pasta.mkdir()
    (pasta / "a.xml").write_bytes(xml)
    (pasta / "b.xml").write_bytes(xml.replace(b'id="12345678"', b'id="12345679"'))
    converter.converter_origem(pasta, tmp_path / "md")
    nomes = sorted(p.name for p in (tmp_path / "md").rglob("*.md"))
    assert all(n.endswith(("-12345678.md", "-12345679.md")) for n in nomes), nomes
