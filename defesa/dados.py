import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def carrega():
    return json.loads((AQUI / "opcoes.json").read_text(encoding="utf-8"))


def opcao(id_):
    for o in carrega()["opcoes"]:
        if o["id"] == id_:
            return o
    raise KeyError(id_)


def eventos(caminho=None):
    linhas = Path(caminho or AQUI / "eventos.jsonl").read_text(encoding="utf-8").splitlines()
    return [json.loads(l) for l in linhas if l.strip()]
