"""Acesso ao INLABS (https://inlabs.in.gov.br), da Imprensa Nacional.

O INLABS disponibiliza um .zip de XML por dia e seção (DO1, DO2, DO3 e extras como DO1E).
Precisa de uma conta gratuita. O login segue o script oficial da Imprensa Nacional
(github.com/Imprensa-Nacional/inlabs): POST em logar.php, cookie "inlabs_session_cookie" e o
cabeçalho "origem" que o próprio script oficial envia para identificar acesso automatizado.

Credenciais vêm das variáveis de ambiente INLABS_EMAIL e INLABS_SENHA (secrets do GitHub).
"""
import http.cookiejar
import os
import re
import time
import urllib.parse
import urllib.request
from datetime import date

from .fonte import USER_AGENT

URL = "https://inlabs.in.gov.br"
ORIGEM_SCRIPT = "736372697074"  # valor usado pelo script oficial da Imprensa Nacional
RE_LINK = re.compile(r"""dl=((\d{4}-\d{2}-\d{2})-(DO[0-9][A-Z0-9]*)\.zip)""", re.I)

_opener = None


def configurado():
    return bool(os.environ.get("INLABS_EMAIL") and os.environ.get("INLABS_SENHA"))


def _sessao():
    """Abre (uma vez por execução) uma sessão autenticada no INLABS."""
    global _opener
    if _opener:
        return _opener
    if not configurado():
        raise RuntimeError("defina INLABS_EMAIL e INLABS_SENHA para usar o INLABS")
    jar = http.cookiejar.CookieJar()
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    op.addheaders = [("User-Agent", USER_AGENT), ("origem", ORIGEM_SCRIPT)]
    dados = urllib.parse.urlencode({"email": os.environ["INLABS_EMAIL"],
                                    "password": os.environ["INLABS_SENHA"]}).encode()
    req = urllib.request.Request(f"{URL}/logar.php", data=dados, method="POST",
                                 headers={"Content-Type": "application/x-www-form-urlencoded"})
    with op.open(req, timeout=60) as r:
        r.read()
    if not any(c.name == "inlabs_session_cookie" for c in jar):
        raise RuntimeError("login no INLABS falhou (confira INLABS_EMAIL e INLABS_SENHA)")
    _opener = op
    return op


def _pediu_login(final, corpo):
    return "acessar.php" in final or b'name="password"' in corpo[:20000]


def _get_logado(url, timeout=120):
    """GET que refaz o login uma vez se a sessão caiu (o INLABS aceita uma sessão por conta)."""
    global _opener
    status, final, corpo = _get(url, timeout=timeout)
    if _pediu_login(final, corpo):
        _opener = None
        time.sleep(5)
        status, final, corpo = _get(url, timeout=timeout)
        if _pediu_login(final, corpo):
            raise RuntimeError("o INLABS pediu login de novo (sessão recusada)")
    return status, final, corpo


def _get(url, tentativas=4, timeout=120):
    erro = None
    for i in range(tentativas):
        try:
            with _sessao().open(url, timeout=timeout) as r:
                return r.status, r.geturl(), r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, url, b""
            erro = e
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            erro = e
        time.sleep(2 ** i * 3)
    raise RuntimeError(f"falha ao acessar {url}: {erro}")


def url_dia(d):
    return f"{URL}/index.php?p={d.isoformat()}"


def url_arquivo(d, secao):
    return f"{URL}/index.php?p={d.isoformat()}&dl={d.isoformat()}-{secao}.zip"


def extrair_arquivos(html, d):
    """Links de .zip de um dia na página do INLABS. Devolve lista de dicts {arquivo, secao, url}."""
    vistos, itens = set(), []
    for arquivo, data_txt, secao in RE_LINK.findall(html):
        if data_txt != d.isoformat() or arquivo in vistos:
            continue
        vistos.add(arquivo)
        itens.append({"arquivo": arquivo, "secao": secao.upper(),
                      "url": url_arquivo(d, secao.upper()), "bytes": None})
    return itens


RE_DATA = re.compile(r"""href=["']\?p=(\d{4}-\d{2}-\d{2})["']""")
_datas = None


def datas_disponiveis():
    """Datas que o INLABS oferece hoje (ele guarda só os últimos meses)."""
    global _datas
    if _datas is None:
        status, final, corpo = _get_logado(f"{URL}/index.php")
        html = corpo.decode("utf-8", "replace")
        if status != 200:
            raise RuntimeError(f"não foi possível abrir a lista de datas do INLABS (HTTP {status})")
        _datas = sorted({date.fromisoformat(t) for t in RE_DATA.findall(html)})
        if not _datas:
            raise RuntimeError("a página do INLABS não listou nenhuma data (formato mudou?)")
    return _datas


def listar_mes(ano, mes):
    """Lista os .zip de XML de cada dia do mês que o INLABS ainda oferece."""
    dias = [d for d in datas_disponiveis() if (d.year, d.month) == (ano, mes)]
    if not dias:
        print(f"  {ano}-{mes:02d}: fora do período do INLABS "
              f"({datas_disponiveis()[0]} a {datas_disponiveis()[-1]})")
    itens = []
    for d in dias:
        status, final, corpo = _get_logado(url_dia(d))
        if status == 404:
            continue
        html = corpo.decode("utf-8", "replace")
        achados = extrair_arquivos(html, d)
        if not achados:
            print(f"  {d}: nenhum .zip na página do dia")
        itens.extend(achados)
    return itens


def baixar(url, destino):
    status, final, corpo = _get_logado(url, timeout=600)
    if status != 200 or not corpo.startswith(b"PK"):
        raise RuntimeError(f"download do INLABS falhou (HTTP {status}, {len(corpo)} bytes): {url}")
    with open(destino, "wb") as f:
        f.write(corpo)
    return len(corpo)
