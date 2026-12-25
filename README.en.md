# 🛡️ AI Defense

[![AI Defense: Which security tool is right for you?](guia/assets/banner-en.jpg)](https://inematds.github.io/defesa-com-ia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A free kit for anyone who manages a company's computers without a security team. It compares six defensive tools (Wazuh, Security Onion, Suricata, Zeek, Shuffle, and the paid Cortex XSIAM platform), shows what each one does and where its limits are, and recommends which one to start with for your situation. It also simulates a fictional attack to show why AI proposes actions and a person approves them. The kit helps you choose. It does not monitor or protect anything on its own.

## 📖 User guide

Read the full guide (landing page and walkthrough) at **https://inematds.github.io/defesa-com-ia/guia/en/**

🎬 Video: https://www.youtube.com/shorts/PZtDbInJccQ (Short, 43 s, in Portuguese: in the kit's simulation, automatic blocking took accounting offline by mistake)

🎬 Video: https://www.youtube.com/watch?v=dIPr1GVMpj0 (4 min 9 s, in Portuguese: build a defense where the AI proposes and you approve, with the limits of each tool)

## Get started by pasting this prompt into your AI assistant

Open Claude Code or Codex in a folder of your own and paste:

```text
Read the repository at https://github.com/inematds/defesa-com-ia (the README and the defesa folder). Explain in plain language what each of the six tools does and where its limits are. Don't install or change anything until I say yes. Once I say yes, download the kit, run the tests, ask me the questions for choosing a tool one at a time (including how many GB of security data we generate per day, if there's a budget), and explain the result. Then run the simulation in both modes.
```

## Comparison (checked on 22/12/2026)

| Tool | What it does | License | Published minimum | Limitations |
|---|---|---|---|---|
| [Wazuh](https://documentation.wazuh.com/current/quickstart.html) 5.0.0 | Monitors computers, servers, and logs and can block threats | GPLv2 and AGPLv3 | Up to 25 computers with 4 vCPU, 8 GB, 120 GB | Central components run only on Linux. Up to 100 computers per server. Version 4.x [cannot be upgraded in place](https://documentation.wazuh.com/current/release-notes/release-5-0-0.html). [AI requires a separate setup](https://wazuh.com/blog/threat-hunting-with-agentic-ai/) |
| [Security Onion](https://docs.securityonion.net/en/3/main/hardware/) 3.5.0 | Centralizes network monitoring and case management, with Suricata and Zeek included | [Elastic License 2.0](https://github.com/Security-Onion-Solutions/securityonion/blob/3/main/LICENSE) | 4 cores, 24 GB, 200 GB, 2 network cards | AI, API access, and notifications are [Pro only](https://securityonion.com/pro). No ARM support |
| [Suricata](https://docs.suricata.io/en/latest/what-is-suricata.html) 8.0.9 | Detects network attacks and can block them | GPLv2 | Depends on traffic | [Does not decrypt encrypted traffic](https://docs.suricata.io/en/latest/configuration/suricata-yaml.html). No dashboard |
| [Zeek](https://docs.zeek.org/en/master/about.html) 9.0.2 | Logs network activity | BSD | Depends on traffic | Passive monitoring. No signature-based detection or dashboard |
| [Shuffle](https://github.com/Shuffle/Shuffle) 2.3.0 | Connects alerts to actions | AGPLv3 | [Lab setup](https://github.com/Shuffle/Shuffle-docs/blob/master/docs/configuration.md) with 2 vCPU, 4 GB, 30 GB | Requires external detection tools. You configure the [AI integration](https://github.com/Shuffle/Shuffle-docs/blob/master/docs/AI.md) locally or in the cloud |
| [Cortex XSIAM](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses) 4.0 | Brings everything together with AI agents | Commercial | 100 GB of data per day | [Sensitive actions require approval. Agent-driven response is in preview](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/learn-about-cortex-xsiam/agentic-ai-in-cortex-xsiam/best-practices-for-using-agentic-ai-in-cortex-xsiam) |

Palo Alto provides Cortex XSIAM pricing by quote. A [public UK government price list](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf) (22/01/2026) lists US$ 400 per GB of daily data and US$ 60 to US$ 140 per employee, depending on the plan. The line item gives no billing period for the per-GB price. This project is independent of the vendors. We based the comparison on their documentation and did not install the tools.

## How much it costs

The guide and the kit are free, and the kit's programs run with no usage charges. For the easiest setup, you use your Claude Code or Codex subscription. If you install a tool later, plan for the hardware it needs. Cortex XSIAM is a paid product, priced by quote.

- **🧠 AI:** Reads the kit, explains the six tools, asks the questions that help you choose, and comments on the result. This uses your plan's limit.
- **⚙️ Software, no AI:** The comparison, limits, choice, simulation, and tests run in Python on your computer, with no internet and no AI usage.

## What’s in the kit

This kit helps you decide which security tool to start with at your company and see where each one falls short before you install anything or pay for it. Here’s what you get:

**The main pieces**

- **[Comparison table](defesa/__main__.py)**: shows what six tools cover side by side: computer monitoring, network monitoring, blocking, dashboards, automation, and AI.
- **[Tool profiles](defesa/opcoes.json)**: shows what each tool does, its license, its published minimum requirements, where it falls short, and links to the sources.
- **[Help choosing](defesa/escolhe.py)**: uses your company size, available memory, and time to tell you where to start, what to add, and which tools don’t fit your needs.
- **[Attack simulation](defesa/simula.py)**: compares an automatic action with one that requires simulated human approval, using fixed rules to play the role of the AI.

**What’s included**

- **[Seven fictional events](defesa/eventos.jsonl)**: feeds the simulation with logins, incorrect passwords, and file changes using entirely fictional data.
- **[21 automated tests](tests/test_defesa.py)**: checks that the comparison table, tool recommendations, and attack simulation work as expected.

---

## Technical setup

Python 3.10 or later. No dependencies, internet access, or AI calls required. Tested on Linux.

```bash
git clone https://github.com/inematds/defesa-com-ia
cd defesa-com-ia
python3 -m unittest discover -s tests
```

| File | Purpose |
|---|---|
| `defesa/opcoes.json` | data on the six tools, including limitations and sources |
| `defesa/escolhe.py` | rules for choosing a tool |
| `defesa/simula.py` | detects, investigates, proposes actions, and isolates using fictional events |
| `defesa/eventos.jsonl` | the 7 fictional events |
| `tests/` | 21 tests |

The memory ranges and the limit of 100 computers come from the documentation. We chose the thresholds of 1 and 5 hours per week. Adjust them in `escolhe.py` if your situation differs. The selector uses the information you provide and asks you to check the host's processor, storage, and operating system. In the simulation, fixed rules play the role of AI, and the approval step is simulated too.

## The process from start to finish

1. ⚙️ View the comparison table with `python3 -m defesa compara`
2. ⚙️ See a tool's limitations and sources with `python3 -m defesa limites wazuh`
3. 🧠 Count the computers and check the host's memory, available hours per week, access to mirrored traffic, and budget. If you have a budget, also find out how many GB of security data you produce per day.
4. ⚙️ Choose a tool with `python3 -m defesa escolhe --computadores 15 --ram 16 --horas 2` (options: `--arquitetura arm`, `--espelho`, `--orcamento`, `--gb-dia 100`)
5. ⚙️ See the risk of automatic response by running `python3 -m defesa simula --modo automatico` and then `--modo aprovacao`
6. 🧠 Check the official documentation for the requirements before installing. They change.
7. ⚙️ After changing the data or rules, run the tests and update `consultado_em`.

## License

This kit uses the MIT license. Each tool has its own license.