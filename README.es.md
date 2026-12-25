# 🛡️ Defensa con IA

[![Defensa con IA: ¿qué herramienta de seguridad te conviene?](guia/assets/banner-es.jpg)](https://inematds.github.io/defesa-com-ia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Un kit gratuito para quienes se ocupan de los equipos informáticos de una empresa y carecen de un equipo de seguridad. Compara seis herramientas de defensa (Wazuh, Security Onion, Suricata, Zeek, Shuffle y la plataforma de pago Cortex XSIAM), muestra qué hace cada una y cuáles son sus límites, y te dice por cuál empezar según tu caso. También simula un ataque ficticio para mostrar por qué la IA propone y una persona aprueba. El kit sirve para tomar decisiones. Por sí solo, no supervisa ni protege ningún sistema.

## 📖 Guía de uso

Guía completa (página de inicio + instrucciones paso a paso) en **https://inematds.github.io/defesa-com-ia/guia/es/**

🎬 Vídeo: https://www.youtube.com/shorts/PZtDbInJccQ (Short, 43 s, en portugués: en la simulación del kit, el bloqueo automático dejó a contabilidad fuera de servicio por error)

🎬 Vídeo: https://www.youtube.com/watch?v=dIPr1GVMpj0 (4 min 9 s, en portugués: monta la defensa en la que la IA propone y tú apruebas, con el límite de cada herramienta)

## Para empezar: pega esta solicitud en tu IA

Abre Claude Code o Codex en una carpeta tuya y pega lo siguiente.

```text
Lee el repositorio https://github.com/inematds/defesa-com-ia (el README y la carpeta defesa). Explícame en lenguaje sencillo qué hace cada una de las seis herramientas y cuáles son sus límites. No instales ni cambies nada hasta que te dé el visto bueno. Cuando te lo dé, descarga el kit, ejecuta las pruebas, hazme las preguntas para elegir una herramienta de una en una (incluida la de cuántos GB de datos de seguridad se generan al día, si hay presupuesto) y explícame el resultado. Después, ejecuta la simulación en los dos modos.
```

## Comparación (consultada el 22/12/2026)

| Herramienta | Qué hace | Licencia | Mínimo publicado | Límites |
|---|---|---|---|---|
| [Wazuh](https://documentation.wazuh.com/current/quickstart.html) 5.0.0 | Supervisa equipos, servidores y registros. Puede bloquear. | GPLv2 y AGPLv3 | 4 vCPU, 8 GB y 120 GB para hasta 25 equipos | El servidor central solo funciona en Linux y admite hasta 100 equipos por servidor. La versión 4.x [no se puede actualizar directamente](https://documentation.wazuh.com/current/release-notes/release-5-0-0.html). [La IA se configura aparte](https://wazuh.com/blog/threat-hunting-with-agentic-ai/). |
| [Security Onion](https://docs.securityonion.net/en/3/main/hardware/) 3.5.0 | Centraliza la supervisión de la red y la gestión de casos, con Suricata y Zeek integrados. | [Elastic License 2.0](https://github.com/Security-Onion-Solutions/securityonion/blob/3/main/LICENSE) | 4 núcleos, 24 GB, 200 GB, 2 tarjetas de red | La IA, la API y las notificaciones están disponibles [solo en Pro](https://securityonion.com/pro). No funciona en ARM. |
| [Suricata](https://docs.suricata.io/en/latest/what-is-suricata.html) 8.0.9 | Detecta ataques en la red y puede bloquearlos. | GPLv2 | Depende del tráfico | [No descifra el tráfico cifrado](https://docs.suricata.io/en/latest/configuration/suricata-yaml.html). Carece de panel. |
| [Zeek](https://docs.zeek.org/en/master/about.html) 9.0.2 | Registra la actividad de la red. | BSD | Depende del tráfico | Es pasivo, carece de panel y no detecta mediante firmas. |
| [Shuffle](https://github.com/Shuffle/Shuffle) 2.3.0 | Vincula alertas con acciones. | AGPLv3 | 2 vCPU, 4 GB y 30 GB para un [laboratorio](https://github.com/Shuffle/Shuffle-docs/blob/master/docs/configuration.md) | Por sí solo, no realiza detecciones. Tú configuras la [IA](https://github.com/Shuffle/Shuffle-docs/blob/master/docs/AI.md), ya sea local o en la nube. |
| [Cortex XSIAM](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses) 4.0 | Integra todo con agentes de IA. | Comercial | 100 GB de datos al día | [Las acciones sensibles requieren aprobación y la respuesta mediante agentes está en versión preliminar](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/learn-about-cortex-xsiam/agentic-ai-in-cortex-xsiam/best-practices-for-using-agentic-ai-in-cortex-xsiam). |

Palo Alto ofrece Cortex XSIAM mediante presupuestos personalizados. Una [lista pública del Gobierno británico](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf) (22/01/2026) indica US$ 400 por GB diario y entre US$ 60 y US$ 140 por empleado, según el plan. En esa línea, el documento no indica a qué período corresponde el precio por GB. Este proyecto es independiente de los fabricantes. La comparación se basa en la documentación y se hizo sin instalar las herramientas.

## Cuánto cuesta

La guía y el kit son gratuitos, y los programas del kit se ejecutan sin cobro por uso. En la forma más fácil, usas tu suscripción de Claude Code o de Codex. Si después vas a instalar una herramienta, ten en cuenta la computadora que requiere. Cortex XSIAM es de pago, con cotización.

- **🧠 IA:** Lee el kit, explica las seis herramientas, hace las preguntas de la elección y comenta el resultado. Eso consume el límite de tu plan.
- **⚙️ Programa, sin IA:** La comparación, los límites, la elección, la simulación y las pruebas se ejecutan en Python en tu computadora, sin internet y sin consumir IA.

## Qué incluye el kit

Este kit te ayuda a decidir con qué herramienta de defensa empezar en tu empresa, conociendo los límites de cada una antes de instalarla o pagar por ella. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Tabla de comparación](defesa/__main__.py)**: muestra lado a lado qué cubren seis herramientas en computadoras, red, bloqueo, panel, automatización e IA.
- **[Ficha de cada herramienta](defesa/opcoes.json)**: muestra qué hace cada herramienta, cuál es su licencia, cuáles son los requisitos mínimos publicados, cuáles son sus límites y dónde consultar las fuentes.
- **[Elección para tu caso](defesa/escolhe.py)**: toma en cuenta el tamaño de tu empresa, la memoria disponible y las horas que puedes dedicarle, y te dice por dónde empezar, qué agregar y qué opciones no te sirven por ahora.
- **[Simulación de un ataque](defesa/simula.py)**: compara una acción automática con otra que requiere la aprobación simulada de una persona. Un conjunto de reglas fijas hace el papel de la IA.

**Qué más incluye**

- **[Siete eventos ficticios](defesa/eventos.jsonl)**: alimentan la simulación con accesos, intentos con contraseñas incorrectas y archivos modificados, sin usar datos reales.
- **[21 pruebas automatizadas](tests/test_defesa.py)**: verifican que la comparación, la elección y la simulación del kit funcionen como se espera.

---

## Instalación técnica

Python 3.10 o posterior, sin dependencias, sin conexión a internet y sin llamadas a servicios de IA. Probado en Linux.

```bash
git clone https://github.com/inematds/defesa-com-ia
cd defesa-com-ia
python3 -m unittest discover -s tests
```

| Archivo | Para qué sirve |
|---|---|
| `defesa/opcoes.json` | Datos de las seis herramientas, con sus límites y fuentes |
| `defesa/escolhe.py` | Reglas para elegir una herramienta |
| `defesa/simula.py` | Detecta, investiga, propone y aísla en una simulación con eventos ficticios |
| `defesa/eventos.jsonl` | Los 7 eventos ficticios |
| `tests/` | 21 pruebas |

Los rangos de memoria y el límite de 100 equipos proceden de la documentación. Los umbrales de 1 y 5 horas semanales son un criterio nuestro. Puedes cambiarlos en `escolhe.py` para adaptarlos a tu caso. La selección se basa en los datos que introduces y te pide que compruebes el procesador, el disco y el sistema operativo de la máquina. En la simulación, unas reglas fijas hacen el papel de la IA y la aprobación también es simulada.

## El proceso, de principio a fin

1. ⚙️ Consulta la tabla con `python3 -m defesa compara`.
2. ⚙️ Consulta los límites de una herramienta y sus fuentes con `python3 -m defesa limites wazuh`.
3. 🧠 Anota cuántos equipos tienes, la memoria de la máquina, las horas disponibles por semana, si puedes obtener una copia del tráfico y el presupuesto. Si hay presupuesto, averigua también cuántos GB de datos de seguridad generas por día.
4. ⚙️ Elige una herramienta con `python3 -m defesa escolhe --computadores 15 --ram 16 --horas 2` (opciones `--arquitetura arm`, `--espelho`, `--orcamento`, `--gb-dia 100`).
5. ⚙️ Comprueba el riesgo de automatizar la respuesta con `python3 -m defesa simula --modo automatico` y luego con `--modo aprovacao`.
6. 🧠 Comprueba los requisitos en la documentación oficial antes de instalar. Pueden cambiar.
7. ⚙️ Si cambias los datos o las reglas, ejecuta las pruebas y actualiza `consultado_em`.

## Licencia

Este kit tiene licencia MIT. Cada herramienta tiene su propia licencia.