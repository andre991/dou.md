"""Acesso ao INLABS (https://inlabs.in.gov.br), da Imprensa Nacional.

O INLABS disponibiliza um .zip de XML por dia e seção (DO1, DO2, DO3 e extras como DO1E).
Precisa de uma conta gratuita. O login segue o script oficial da Imprensa Nacional
(github.com/Imprensa-Nacional/inlabs): POST em logar.php, cookie "inlabs_session_cookie" e o
cabeçalho "origem" que o próprio script oficial envia para identificar acesso automatizado.

Credenciais vêm das variáveis de ambiente INLABS_EMAIL e INLABS_SENHA (secrets do GitHub).
"""
import calendar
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


def listar_mes(ano, mes):
    """Lista os .zip de XML de cada dia do mês (até hoje)."""
    hoje = date.today()
    itens, dias_uteis = [], 0
    for dia in range(1, calendar.monthrange(ano, mes)[1] + 1):
        d = date(ano, mes, dia)
        if d > hoje:
            break
        if d.weekday() < 5:
            dias_uteis += 1
        status, final, corpo = _get(url_dia(d))
        if status == 404:
            continue
        html = corpo.decode("utf-8", "replace")
        if "acessar.php" in final or 'name="password"' in html:
            raise RuntimeError("o INLABS pediu login de novo (sessão recusada)")
        itens.extend(extrair_arquivos(html, d))
    if not itens and dias_uteis >= 3:
        # Mês com dias úteis e nenhum arquivo: o INLABS não tem esse período ou a página mudou.
        raise RuntimeError(f"INLABS não listou nenhum arquivo para {ano}-{mes:02d}")
    return itens


def baixar(url, destino):
    status, final, corpo = _get(url, timeout=600)
    if status != 200 or not corpo.startswith(b"PK"):
        raise RuntimeError(f"download do INLABS falhou (HTTP {status}, {len(corpo)} bytes): {url}")
    with open(destino, "wb") as f:
        f.write(corpo)
    return len(corpo)
