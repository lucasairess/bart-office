"""Procura chaves, e-mails, telefones e caminhos pessoais em uma pasta.
Uso: python conferir.py <pasta> [palavra que não pode aparecer ...]
Mostra só o arquivo, a linha e o tipo, nunca o valor. Não olha imagens nem o histórico do Git."""
import pathlib, re, sys

PULAR = {".git", "node_modules", "__pycache__", ".venv"}
REGRAS = {
    "chave privada": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "chave de serviço": r"\b(?:sk-[\w-]{20,}|gh[pousr]_\w{30,}|github_pat_\w{30,}|xox[abpr]-[\w-]{10,}|AKIA[0-9A-Z]{16}|AIza[\w-]{35})",
    "chave de robô do Telegram": r"\b\d{8,11}:[\w-]{35}\b",
    "senha ou chave escrita": r"(?i)\b(?:senha|password|passwd|secret|token|api_?key)\b[\"']?\s*[:=]\s*[\"'][^\"'\s{}]{8,}[\"']",
    "e-mail": r"\b[\w.+-]+@(?!example\.|exemplo\.)[\w-]+\.[a-zA-Z]{2,}\b",
    "telefone": r"(?<!\d)(?:\+55\s?)?\(?\d{2}\)?\s?9\d{4}-?\d{4}(?!\d)",
    "caminho pessoal": r"(?i)(?:[a-z]:[\\/]+users[\\/]+|/home/|/Users/)[\w.-]+",
    "endereço do Tailscale": r"\b[\w-]+\.[\w-]+\.ts\.net\b",
}


def conferir(pasta, palavras=()):
    regras = {k: re.compile(v) for k, v in REGRAS.items()}
    regras.update({f"palavra proibida {i}": re.compile(r"(?<!\w)" + re.escape(p) + r"(?!\w)", re.I) for i, p in enumerate(palavras, 1)})
    achados, fora = [], []
    for arq in sorted(pathlib.Path(pasta).rglob("*")):
        rel = arq.relative_to(pasta)
        if not arq.is_file() or PULAR & set(rel.parts):
            continue
        for tipo, r in regras.items():
            if tipo.startswith("palavra") and r.search(rel.as_posix()):
                achados.append((rel.as_posix(), 0, tipo))
        try:
            texto = arq.read_text("utf-8")
        except (UnicodeDecodeError, OSError):
            fora.append(rel.as_posix())
            continue
        for n, linha in enumerate(texto.splitlines(), 1):
            achados += [(rel.as_posix(), n, tipo) for tipo, r in regras.items() if r.search(linha)]
    return achados, fora


if __name__ == "__main__":
    if len(sys.argv) < 2 or not pathlib.Path(sys.argv[1]).is_dir():
        sys.exit(__doc__)
    achados, fora = conferir(sys.argv[1], sys.argv[2:])
    for arq, n, tipo in achados:
        print(f"{arq}:{n}  {tipo}")
    for arq in fora:
        print(f"{arq}  não é texto, confira à mão")
    print(f"{len(achados)} ponto(s) para revisar.")
    sys.exit(1 if achados else 0)
