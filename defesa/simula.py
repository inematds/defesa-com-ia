"""Mini-SOC didático com eventos FICTÍCIOS: detecta, investiga, propõe e só age com aprovação.

O papel da IA é feito por regras fixas: não há modelo de IA aqui, e a aprovação também é simulada.
Mostra duas coisas: por que a investigação junta alertas soltos e por que ação automática derruba gente inocente.
As etapas não leem o campo "legitimo"; ele é o gabarito, usado só no placar final.
"""


def detecta(eventos):
    """Regras simples, como as de uma ferramenta real recém-instalada."""
    alertas = []
    for e in eventos:
        if e["tipo"] == "login_falhou" and e["vezes"] >= 20:
            alertas.append({"regra": "muitas senhas erradas", "evento": e})
        elif e["tipo"] == "arquivos_alterados" and e["vezes"] >= 1000:
            alertas.append({"regra": "muitos arquivos alterados", "evento": e})
    return alertas


def investiga(alertas, eventos):
    """Junta os alertas por computador e procura uma entrada de fora depois das senhas erradas."""
    casos = {}
    for a in alertas:
        casos.setdefault(a["evento"]["computador"], []).append(a)
    saida = []
    for pc, lista in casos.items():
        atacou = {a["evento"].get("origem") for a in lista if a["regra"] == "muitas senhas erradas"}
        entrou = [e for e in eventos if e["computador"] == pc and e["tipo"] == "login_ok" and e.get("origem") in atacou]
        provas = [f'{a["evento"]["hora"]} {a["regra"]} ({a["evento"]["vezes"]})' for a in lista]
        provas += [f'{e["hora"]} entrou com sucesso, da mesma origem das senhas erradas' for e in entrou]
        grave = bool(entrou)
        saida.append({"computador": pc, "gravidade": "alta" if grave else "a confirmar", "provas": sorted(provas),
                      "proposta": "isolar o computador" if grave else "ligar para a pessoa antes de agir"})
    return saida


def roda(eventos, modo="aprovacao"):
    """modo: 'automatico' isola todo caso; 'aprovacao' isola só o caso grave que uma pessoa aprovou."""
    if modo not in ("automatico", "aprovacao"):
        raise ValueError("modo: automatico ou aprovacao")
    alertas = detecta(eventos)
    casos = investiga(alertas, eventos)
    isolados = [c["computador"] for c in casos if modo == "automatico" or c["gravidade"] == "alta"]
    atacados = {e["computador"] for e in eventos if not e["legitimo"]}
    return {"modo": modo, "eventos": len(eventos), "alertas": len(alertas), "casos": casos, "isolados": isolados,
            "inocentes_parados": [p for p in isolados if p not in atacados],
            "ataques_nao_vistos": sorted(atacados - {c["computador"] for c in casos})}


def texto(r):
    s = [f'SIMULAÇÃO DIDÁTICA (eventos fictícios, regras fixas no papel da IA) · modo {r["modo"]}', f'{r["eventos"]} eventos -> {r["alertas"]} alertas -> {len(r["casos"])} casos']
    for c in r["casos"]:
        s.append(f'\n{c["computador"]} · gravidade {c["gravidade"]}')
        s += [f"  {p}" for p in c["provas"]] + [f'  proposta: {c["proposta"]}']
    s.append(f'\nIsolados: {", ".join(r["isolados"]) or "nenhum"}')
    s.append(f'Parados sem culpa: {", ".join(r["inocentes_parados"]) or "nenhum"}')
    s.append(f'Ataques que nenhuma regra viu: {", ".join(r["ataques_nao_vistos"]) or "nenhum"}')
    return "\n".join(s)
