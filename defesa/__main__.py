import argparse, json, sys
from . import VERSAO, dados, escolhe, simula

SINAL = {"sim": "sim", "parte": "em parte", "nao": "não"}


def compara():
    d = dados.carrega()
    cab = ["ferramenta"] + list(d["camadas"]) + ["grátis"]
    linhas = [[o["nome"]] + [SINAL[o["cobre"][c]] for c in d["camadas"]] + ["sim" if o["gratis"] else "não"] for o in d["opcoes"]]
    larg = [max(len(l[i]) for l in [cab] + linhas) for i in range(len(cab))]
    corpo = "\n".join("  ".join(v.ljust(larg[i]) for i, v in enumerate(l)).rstrip() for l in [cab] + linhas)
    return corpo + f'\n\nConsultado em {d["consultado_em"]} na documentação de cada projeto.'


def limites(id_):
    o = dados.opcao(id_)
    return "\n".join([f'{o["nome"]} {o["versao"]}: {o["papel"]}', f'Licença: {o["licenca"]}', f'Mínimo: {o["minimo"]["texto"]}',
                      "Onde ela para:"] + [f"  - {l}" for l in o["limites"]] + ["Fontes:"] + [f"  {f}" for f in o["fontes"]])


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m defesa", description="Compara ferramentas de defesa, ajuda a escolher e simula um SOC.")
    p.add_argument("--versao", action="version", version=VERSAO)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("compara", help="tabela: o que cada uma cobre")
    l = s.add_parser("limites", help="onde uma ferramenta para, com fontes")
    l.add_argument("ferramenta", choices=[o["id"] for o in dados.carrega()["opcoes"]])
    e = s.add_parser("escolhe", help="por onde começar no seu caso")
    e.add_argument("--computadores", type=int, required=True)
    e.add_argument("--ram", type=int, required=True, help="memória em GB da máquina que vai rodar a defesa")
    e.add_argument("--horas", type=float, required=True, help="horas por semana para olhar os alertas")
    e.add_argument("--arquitetura", choices=["x86", "arm"], default="x86")
    e.add_argument("--espelho", action="store_true", help="tem cópia do tráfego da rede")
    e.add_argument("--orcamento", action="store_true", help="tem verba para plataforma paga")
    e.add_argument("--gb-dia", type=float, help="GB de dados de segurança por dia; sem isso, a plataforma paga fica em aberto")
    m = s.add_parser("simula", help="mini-SOC com eventos fictícios")
    m.add_argument("--modo", choices=["automatico", "aprovacao"], default="aprovacao")
    m.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    try:
        if a.cmd == "compara":
            print(compara())
        elif a.cmd == "limites":
            print(limites(a.ferramenta))
        elif a.cmd == "escolhe":
            print(escolhe.texto(escolhe.escolhe(a.computadores, a.ram, a.horas, a.arquitetura, a.espelho, a.orcamento, a.gb_dia)))
        else:
            r = simula.roda(dados.eventos(), a.modo)
            print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else simula.texto(r))
    except ValueError as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
