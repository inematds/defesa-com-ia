"""Diz por onde começar, o que somar depois e o que não serve, com o motivo de cada um."""
from .dados import opcao


def escolhe(computadores, ram_gb, horas_semana, arquitetura="x86", espelho=False, orcamento=False, gb_dia=None):
    """horas_semana = horas que uma pessoa tem para olhar os alertas. gb_dia = dados de segurança por dia
    (None = não sei). O programa só confere o que foi informado; processador, disco e sistema ele manda conferir."""
    if computadores < 1 or ram_gb < 0 or horas_semana < 0 or (gb_dia or 0) < 0:
        raise ValueError("use números positivos, com pelo menos 1 computador")
    if arquitetura not in ("x86", "arm"):
        raise ValueError("arquitetura: x86 ou arm")
    comeca, soma, falta, fora = [], [], [], []

    if horas_semana < 1:
        return {"comeca": [], "soma": [], "falta": [], "fora": [], "aviso":
                "Ninguém olha os alertas. Antes de instalar qualquer ferramenta, reserve pelo menos 1 hora por semana de "
                "uma pessoa ou contrate quem olhe. Alerta sem leitor não defende nada."}

    pede = 8 if computadores <= 25 else 16
    cpu, disco = (4, 120) if computadores <= 25 else (8, 160) if computadores <= 50 else (8, 230)
    if computadores > 100:
        fora.append(("wazuh", "Em um servidor só, o Wazuh atende até 100 computadores. Acima disso, planeje a instalação distribuída."))
    elif ram_gb >= pede:
        comeca.append(("wazuh", f"Vigia os {computadores} computadores. A memória basta (pede {pede} GB). Falta você conferir na máquina: "
                       f"{cpu} processadores virtuais, {disco} GB de disco e Linux de 64 bits."))
    else:
        fora.append(("wazuh", f"Para {computadores} computadores ele pede {pede} GB de memória; você informou {ram_gb}."))
    livre = ram_gb - (pede if comeca else 0)

    if arquitetura == "arm":
        fora.append(("securityonion", "Não roda em ARM, só em Intel ou AMD."))
    elif not espelho:
        fora.append(("securityonion", "Sem cópia do tráfego (porta espelho), ele não tem o que olhar na rede."))
    elif livre < 24:
        fora.append(("securityonion", f"Pede 24 GB só para ele; sobram {livre}."))
    elif horas_semana < 5:
        fora.append(("securityonion", "Gera muita coisa para investigar; com menos de 5 horas por semana os alertas acumulam."))
    else:
        soma.append(("securityonion", "Você tem máquina, cópia do tráfego e tempo para investigar a rede."))

    tem_so = any(i == "securityonion" for i, _ in soma)
    if tem_so:
        fora.append(("suricata", "Já vem dentro do Security Onion."))
        fora.append(("zeek", "Já vem dentro do Security Onion."))
    elif espelho:
        soma.append(("suricata", "Reconhece ataques conhecidos na cópia do tráfego que você já tem."))
        if horas_semana >= 5:
            soma.append(("zeek", "Guarda o diário da rede para investigar depois."))
        else:
            fora.append(("zeek", "O diário só ajuda quem tem tempo de investigar."))
    else:
        fora.append(("suricata", "Precisa ver o tráfego: porta espelho ou ficar no caminho da rede."))
        fora.append(("zeek", "Precisa ver o tráfego: porta espelho."))

    if tem_so:
        livre -= 24
    if comeca or soma:
        onde = "" if livre >= 8 else f" Nesta máquina não cabe junto: uso real pede 8 GB e sobram {max(livre, 0)}. Use outra máquina ou aumente a memória."
        soma.append(("shuffle", "Só depois que os alertas estiverem calibrados, e com aprovação humana nas ações." + onde))
    else:
        fora.append(("shuffle", "Sem uma ferramenta que gere alerta, não há o que automatizar."))

    if orcamento and gb_dia is None:
        falta.append(("xsiam", "Quantos GB de dados de segurança por dia? O contrato parte de 100. Sem esse número, não dá para descartar nem indicar."))
    elif orcamento and gb_dia >= 100:
        soma.append(("xsiam", "Você tem orçamento e volume para pedir proposta. Compare com a pilha gratuita antes."))
    else:
        fora.append(("xsiam", "O contrato parte de 100 GB de dados por dia" + ("." if orcamento else ", e você não informou orçamento.")))

    aviso = "" if comeca or soma else "Nada disso cabe na sua máquina hoje. Comece pelo básico: cópia de segurança, atualização e verificação em duas etapas."
    return {"comeca": comeca, "soma": soma, "falta": falta, "fora": fora, "aviso": aviso}


def texto(r):
    s = []
    for titulo, chave in (("COMECE POR", "comeca"), ("SOME DEPOIS", "soma"), ("FALTA INFORMAÇÃO", "falta"), ("NÃO SERVE AGORA", "fora")):
        if r[chave]:
            s.append(titulo)
            s += [f"  {opcao(i)['nome']}: {m}" for i, m in r[chave]]
    if r["aviso"]:
        s.append("AVISO\n  " + r["aviso"])
    return "\n".join(s)
