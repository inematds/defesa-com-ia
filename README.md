# 🛡️ Defesa com IA

[![Defesa com IA: qual ferramenta de segurança serve para você?](guia/assets/banner.jpg)](https://inematds.github.io/defesa-com-ia/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Um kit gratuito para quem cuida dos computadores de uma empresa e não tem equipe de segurança. Ele compara seis ferramentas de defesa (Wazuh, Security Onion, Suricata, Zeek, Shuffle e a plataforma paga Cortex XSIAM), mostra o que cada uma faz e onde ela para, e diz por qual começar no seu caso. Também simula um ataque inventado para mostrar por que a IA propõe e uma pessoa aprova. O kit ajuda a decidir; ele não vigia nem protege nada sozinho.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/defesa-com-ia/guia/**

🎬 Vídeo: https://www.youtube.com/shorts/PZtDbInJccQ (Short, 43 s: na simulação do kit, o bloqueio automático parou a contabilidade por engano)

🎬 Vídeo: https://www.youtube.com/watch?v=dIPr1GVMpj0 (4 min 9 s: monte a defesa em que a IA propõe e você aprova, com o limite de cada ferramenta)

## Para começar: cole este pedido na sua IA

Abra o Claude Code ou o Codex numa pasta sua e cole:

```text
Leia o repositório https://github.com/inematds/defesa-com-ia (o README e a pasta defesa). Me explique em linguagem simples o que cada uma das seis ferramentas faz e onde ela para. Não instale nem mude nada antes do meu sim. Com o meu sim, baixe o kit, rode os testes, me faça as perguntas da escolha uma por vez (inclusive quantos GB de dados de segurança por dia, se houver verba) e me explique o resultado. Depois rode a simulação nos dois modos.
```

## Comparação (consultada em 22/12/2026)

| Ferramenta | Faz | Licença | Mínimo publicado | Onde para |
|---|---|---|---|---|
| [Wazuh](https://documentation.wazuh.com/current/quickstart.html) 5.0.0 | Vigia computadores, servidores e registros; pode bloquear | GPLv2 e AGPLv3 | Até 25 computadores: 4 vCPU, 8 GB, 120 GB | Central só em Linux; até 100 computadores por servidor; a 4.x [não atualiza por cima](https://documentation.wazuh.com/current/release-notes/release-5-0-0.html); [IA é receita à parte](https://wazuh.com/blog/threat-hunting-with-agentic-ai/) |
| [Security Onion](https://docs.securityonion.net/en/3/main/hardware/) 3.5.0 | Central de rede e casos, com Suricata e Zeek dentro | [Elastic License 2.0](https://github.com/Security-Onion-Solutions/securityonion/blob/3/main/LICENSE) | 4 núcleos, 24 GB, 200 GB, 2 placas de rede | IA, API e notificações [só na Pro](https://securityonion.com/pro); não roda em ARM |
| [Suricata](https://docs.suricata.io/en/latest/what-is-suricata.html) 8.0.9 | Reconhece ataques na rede; pode bloquear | GPLv2 | Depende do tráfego | [Não decifra tráfego criptografado](https://docs.suricata.io/en/latest/configuration/suricata-yaml.html); sem painel |
| [Zeek](https://docs.zeek.org/en/master/about.html) 9.0.2 | Escreve o diário da rede | BSD | Depende do tráfego | É passivo; não é detector por assinatura; sem painel |
| [Shuffle](https://github.com/Shuffle/Shuffle) 2.3.0 | Liga alerta a ação | AGPLv3 | [Laboratório](https://github.com/Shuffle/Shuffle-docs/blob/master/docs/configuration.md): 2 vCPU, 4 GB, 30 GB | Não detecta nada sozinho; [IA](https://github.com/Shuffle/Shuffle-docs/blob/master/docs/AI.md) local ou de nuvem, ligada por você |
| [Cortex XSIAM](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses) 4.0 | Junta tudo, com agentes de IA | Comercial | 100 GB de dados por dia | [Ação sensível espera aprovação; a resposta por agente é prévia](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/learn-about-cortex-xsiam/agentic-ai-in-cortex-xsiam/best-practices-for-using-agentic-ai-in-cortex-xsiam) |

Preço do Cortex XSIAM: a Palo Alto trabalha com proposta. Uma [lista pública do governo britânico](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf) (22/01/2026) traz US$ 400 por GB diário e de US$ 60 a US$ 140 por funcionário, conforme o plano; o documento não diz, nessa linha, a que período o valor por GB se refere. Este projeto não é dos fabricantes, e nós não instalamos as ferramentas: a comparação vem da documentação.

## Quanto custa

O guia e o kit são gratuitos, e os programas do kit rodam sem cobrança por uso. No jeito mais fácil, você usa a sua assinatura do Claude Code ou do Codex. Se for instalar uma ferramenta depois, conte com a máquina que ela pede. O Cortex XSIAM é pago, sob proposta.

- **🧠 IA:** Lê o kit, explica as seis ferramentas, faz as perguntas da escolha e comenta o resultado. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Comparação, limites, escolha, simulação e testes rodam em Python no seu computador, sem internet e sem gastar IA.

## O que vem no kit

Este kit serve para você decidir por qual ferramenta de defesa começar na sua empresa, sabendo onde cada uma para, antes de instalar ou pagar. Para isso, você recebe:

**As peças principais**

- **[Tabela de comparação](defesa/__main__.py)**: mostra lado a lado o que seis ferramentas cobrem: computador, rede, bloqueio, painel, automação e IA.
- **[Ficha de cada ferramenta](defesa/opcoes.json)**: mostra o papel, a licença, o mínimo publicado, onde a ferramenta para e os endereços das fontes.
- **[Escolha para o seu caso](defesa/escolhe.py)**: lê o tamanho da empresa, a memória e as horas livres e diz por onde começar, o que somar e o que não serve.
- **[Simulação de ataque](defesa/simula.py)**: compara uma ação automática com outra com aprovação humana simulada; regras fixas fazem o papel da IA.

**O que vem junto**

- **[Sete eventos inventados](defesa/eventos.jsonl)**: alimentam a simulação com entradas, senhas erradas e arquivos alterados, sem nenhum dado real.
- **[21 testes automáticos](tests/test_defesa.py)**: conferem se a comparação, a escolha e a simulação do kit respondem como esperado.

---

## Instalação técnica

Python 3.10 ou mais novo, sem dependências, sem internet e sem chamada de IA. Testado em Linux.

```bash
git clone https://github.com/inematds/defesa-com-ia
cd defesa-com-ia
python3 -m unittest discover -s tests
```

| Arquivo | Para quê |
|---|---|
| `defesa/opcoes.json` | dados das seis ferramentas, com limites e fontes |
| `defesa/escolhe.py` | regras da escolha |
| `defesa/simula.py` | detecta, investiga, propõe e isola, com eventos fictícios |
| `defesa/eventos.jsonl` | os 7 eventos inventados |
| `tests/` | 21 testes |

As faixas de memória e o limite de 100 computadores vêm da documentação. Os cortes de 1 e 5 horas por semana são critério nosso; mude em `escolhe.py` se o seu caso for outro. A escolha só confere o que você informa: processador, disco e sistema da máquina ela manda você conferir. Na simulação, regras fixas fazem o papel da IA e a aprovação também é simulada.

## O processo, do início ao fim

1. ⚙️ Ver a tabela: `python3 -m defesa compara`
2. ⚙️ Ver onde uma ferramenta para, com fontes: `python3 -m defesa limites wazuh`
3. 🧠 Levantar computadores, memória da máquina, horas por semana, cópia do tráfego e verba. Com verba, também os GB de dados de segurança por dia.
4. ⚙️ Escolher: `python3 -m defesa escolhe --computadores 15 --ram 16 --horas 2` (opções: `--arquitetura arm`, `--espelho`, `--orcamento`, `--gb-dia 100`)
5. ⚙️ Ver o risco do automático: `python3 -m defesa simula --modo automatico` e depois `--modo aprovacao`
6. 🧠 Conferir os requisitos na documentação oficial antes de instalar. Eles mudam.
7. ⚙️ Mexeu nos dados ou nas regras: rode os testes e atualize `consultado_em`.

## Licença

MIT para este kit. Cada ferramenta tem a sua licença.
