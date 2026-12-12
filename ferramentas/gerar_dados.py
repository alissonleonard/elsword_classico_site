"""Gera site/js/dados.js e site/js/print_exemplo.js a partir de conteudo/.

    python ferramentas/gerar_dados.py             grava os arquivos
    python ferramentas/gerar_dados.py --conferir  só confere (sai com erro se estiverem desatualizados)
"""

import base64
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONTEUDO = RAIZ / "conteudo"
DADOS = RAIZ / "site" / "js" / "dados.js"
PRINT_EXEMPLO = RAIZ / "site" / "js" / "print_exemplo.js"


def ler_texto(caminho: Path) -> str:
    return caminho.read_text(encoding="utf-8").replace("\r\n", "\n")


def montar_dados() -> str:
    def ler_json(nome: str):
        return json.loads(ler_texto(CONTEUDO / nome))

    dados = {
        "bosses": ler_json("bosses.json"),
        "conjuntos": ler_json("conjuntos.json"),
        "guiaUp": ler_json("guia_up.json"),
        "personagens": ler_json("personagens.json"),
        "svgPecas": {arquivo.stem: ler_texto(arquivo).strip() for arquivo in sorted((CONTEUDO / "pecas").glob("*.svg"))},
        "svgEmblema": ler_texto(CONTEUDO / "emblema.svg").strip(),
    }
    return f"const DADOS = {json.dumps(dados, ensure_ascii=False, indent=1)};\n"


def montar_print_exemplo() -> str:
    imagem = base64.b64encode((CONTEUDO / "print_exemplo.png").read_bytes()).decode("ascii")
    return f"const PRINT_EXEMPLO = 'data:image/png;base64,{imagem}';\n"


def main() -> None:
    arquivos = {DADOS: montar_dados(), PRINT_EXEMPLO: montar_print_exemplo()}
    if "--conferir" in sys.argv:
        atrasados = [
            caminho.relative_to(RAIZ).as_posix()
            for caminho, conteudo in arquivos.items()
            if not caminho.exists() or caminho.read_text(encoding="utf-8").replace("\r\n", "\n") != conteudo
        ]
        if atrasados:
            sys.exit(f"Desatualizado: {', '.join(atrasados)}. Rode: python ferramentas/gerar_dados.py")
        print("site/js em dia com conteudo/.")
        return
    for caminho, conteudo in arquivos.items():
        caminho.write_text(conteudo, encoding="utf-8", newline="\n")
    print("site/js/dados.js e site/js/print_exemplo.js atualizados.")


if __name__ == "__main__":
    main()
