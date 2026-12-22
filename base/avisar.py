"""Uso: python avisar.py <id do agente> <trabalhando|espera|livre> "o que está fazendo" """
import json, os, pathlib, sys, time

AQUI = pathlib.Path(__file__).resolve().parent
IDS = [a["id"] for a in json.loads((AQUI / "equipe.json").read_text("utf-8"))]
SITUACOES = ("trabalhando", "espera", "livre")

if len(sys.argv) < 3 or sys.argv[1] not in IDS or sys.argv[2] not in SITUACOES:
    sys.exit(f"{__doc__}\nAgentes: {', '.join(IDS) or 'nenhum. Preencha o equipe.json'}")

pasta = AQUI / "estado"
pasta.mkdir(exist_ok=True)
dados = {"status": sys.argv[2], "faz": " ".join(sys.argv[3:])[:120], "desde": time.time()}
novo = pasta / f"{sys.argv[1]}.{os.getpid()}.tmp"
novo.write_text(json.dumps(dados, ensure_ascii=False), "utf-8")
novo.replace(pasta / f"{sys.argv[1]}.json")  # troca de uma vez, para a tela nunca ler pela metade
