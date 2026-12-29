# AI Security Journey

A network and security engineer's year-long move into AI security, documented in public.

I design and build secure networks in the UK defence supply chain, working mainly with Cisco, FortiGate and VMware alongside frameworks like DefStan 05-139, CSMv4 and NIST CSF 2.0. In 2027 I'm adding AI security and assurance to that skill set: learning how LLM applications are attacked and defended, and how to assure them in regulated environments.

This repo holds the code, write-ups and lessons learned along the way, including what didn't work.

## The plan

| Phase | When | Focus |
| --- | --- | --- |
| Christmas sprint | Dec 2026 | Python foundations, network automation, first LLM API script |
| 1. Foundations | Jan–Feb 2027 | Python and APIs, LLM basics, MCP, OWASP LLM Top 10, MITRE ATLAS |
| 2. Attack and defend | Mar–May 2027 | Prompt injection, RAG security, evals, secure AI gateway design |
| Automation track | Feb–May 2027 | Terraform, Ansible, Python and infrastructure as code |
| 3. Governance and assurance | Jun–Aug 2027 | NIST AI RMF, ISO/IEC 42001, MOD JSP 936 |
| 4. Certify | Sep–Dec 2027 | Practical AI security certification |

## Artefacts

| # | Artefact | Status |
| --- | --- | --- |
| 0 | FortiGate rule review with an LLM (first script) | Planned |
| 1 | Threat model of an LLM-powered tool (OWASP LLM Top 10, MITRE ATLAS) | Planned |
| 2 | Vulnerable RAG app: attacked, then hardened | Planned |
| 3 | Secure AI gateway reference design | Planned |
| 4 | AI Secure by Design assessment pack | Planned |
| 5 | LLM-reviewed firewall changes (IaC) | Planned |

## Progress log

### December 2026

- Set up the dev environment: Python, VS Code, Git
- Started Google's Python Class and Kirk Byers' Python course (week 1 complete)
- Announced the journey on LinkedIn
- **Interface status parser** ([code](exercises/week01-interface-parser/)): parses Cisco
  `show ip interface brief` output (sample data) and flags interfaces needing attention,
  with the reason
    - Tested against a clean sample, an all-down file, and stray blank and prompt lines
    - Found a data-quality bug with `repr()`: a stray `"""` made an up/up interface
      read as down. An exact match exposed it; a substring check would have hidden it
    - Known limitation: assumes the header is the first line

## A note on content

Everything here is built and tested in my own home lab using generic examples. Nothing relates to any client, employer, system or programme.

## Licence

Code is released under the [MIT Licence](LICENSE). Written content is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
