"""Gera o zip de entrega N2_Cancado_Oliveira_Costa.zip com o código, os dados, os documentos e as saídas."""
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NOME_ZIP = "N2_Cancado_Oliveira_Costa.zip"
PASTAS = ["codigo", "corpus", "saidas"]
ARQUIVOS = [
    "perguntas_avaliacao.csv",
    "perguntas_novas.csv",
    "perguntas_fora_dominio.csv",
    "perguntas_auditoria.txt",
    "respostas_marcadas.csv",
    "requirements.txt",
    "artigo.pdf",
    "apresentacao.pdf",
    "README.md",
    "roteiro_slides.pdf",
    "docs/AUDITORIA.md",
]


def ignorar(caminho):
    """Diz se o arquivo fica fora do zip (cache do Python)."""
    return "__pycache__" in caminho.parts or caminho.suffix == ".pyc"


def listar_arquivos():
    """Devolve os arquivos que entram no zip e os itens esperados que não foram encontrados."""
    entram, faltando = [], []
    for pasta in PASTAS:
        base = RAIZ / pasta
        if not base.is_dir():
            faltando.append(pasta + "/")
            continue
        entram += sorted(p for p in base.rglob("*") if p.is_file() and not ignorar(p))
    for nome in ARQUIVOS:
        caminho = RAIZ / nome
        if caminho.is_file():
            entram.append(caminho)
        else:
            faltando.append(nome)
    return entram, faltando


def gerar_zip(destino):
    """Grava o zip em destino, lista o que entrou e avisa o que faltou."""
    destino = Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    caminho_zip = destino / NOME_ZIP
    entram, faltando = listar_arquivos()
    with zipfile.ZipFile(caminho_zip, "w", zipfile.ZIP_DEFLATED) as z:
        for arquivo in entram:
            nome = arquivo.relative_to(RAIZ).as_posix()
            z.write(arquivo, nome)
            print(f"  + {nome}")
    print(f"\n{len(entram)} arquivos em {caminho_zip}")
    for nome in faltando:
        print(f"AVISO: não encontrado: {nome}")
    return caminho_zip, faltando


def principal():
    """Gera o zip na raiz do projeto ou na pasta passada como primeiro argumento."""
    destino = sys.argv[1] if len(sys.argv) > 1 else RAIZ
    _, faltando = gerar_zip(destino)
    if faltando:
        sys.exit(1)


if __name__ == "__main__":
    principal()
