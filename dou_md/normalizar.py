"""Leva o frontmatter dos .md já gravados ao formato comum, sem baixar nada.

Uso: python -m dou_md.normalizar [pasta]   (padrão: dados)
Serve também para .zip antigos baixados das Releases depois de extraídos.
"""
import sys
from pathlib import Path

from .comum import ler_frontmatter
from .converter import frontmatter, padronizar


def normalizar(pasta):
    total = mudados = 0
    for arq in sorted(Path(pasta).rglob("*.md")):
        texto = arq.read_text(encoding="utf-8")
        meta, corpo = ler_frontmatter(texto)
        if not meta:
            continue
        total += 1
        novo = frontmatter(padronizar(meta)) + corpo
        if novo != texto:
            arq.write_text(novo, encoding="utf-8")
            mudados += 1
    return total, mudados


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    total, mudados = normalizar(argv[0] if argv else "dados")
    print(f"{total} arquivos, {mudados} atualizados")
    return 0


if __name__ == "__main__":
    sys.exit(main())
