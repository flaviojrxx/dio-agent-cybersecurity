# DIO Agent — Especialização em Análise de Vulnerabilidades

Evolução do **DIO Agent** executado via **Hermes**, especializado na área de **Cibersegurança (AppSec e Defesa)** por meio de engenharia de contexto baseada exclusivamente em arquivos Markdown.

## Por que esta especialização?
Agentes genéricos costumam sugerir comandos imediatos sem avaliar o ambiente ou entregam respostas superficiais sobre falhas de código. Esta evolução transforma o agente em um analista defensivo que investiga o contexto antes de agir, padroniza a avaliação de riscos (Impacto, Probabilidade e Severidade) e mapeia técnicas no framework **MITRE ATT&CK**.

## Arquivos Criados e Alterados
- `skills/vulnerability-analysis/SKILL.md`: Roteiro operacional com regras de investigação de contexto, análise de código e padronização de severidade.
- `skills/vulnerability-analysis/README.md`: Documentação de uso e funcionamento da skill.
- `agent/knowledge/security-basics.md`: Base de conhecimento sobre risco, vulnerabilidade, tríade CIA e boas práticas defensivas.
- `agent/persona.md`: Ajuste comportamental para atuação investigativa e defensiva.
- `AGENTS.md`: Registro da skill `vulnerability-analysis` na tabela de capacidades do agente.
- `app.py`: Aplicação Python utilizada nos testes de detecção e mitigação de SQL Injection.

## Melhoria Aplicada
Foi implementada a **padronização estruturada de análise de risco** (Impacto, Probabilidade e Severidade) aliada ao mapeamento obrigatório no **MITRE ATT&CK**, garantindo relatórios consistentes e comparáveis entre diferentes cenários de código e infraestrutura.

## Como Executar
1. Clone este repositório e acesse a pasta raiz pelo terminal:
   ```bash
   git clone [https://github.com/flaviojrxx/dio-agent-cybersecurity.git](https://github.com/flaviojrxx/dio-agent-cybersecurity.git)
   cd dio-agent-cybersecurity
   ```
2. Inicie o agente pelo Hermes dentro do diretório do projeto:
   ```bash
   hermes
   ```

## Testes Realizados
- **Análise de Código Vulnerável (`app.py`):** Identificação de falha de SQL Injection por concatenação de string, mapeamento da técnica no MITRE ATT&CK (`T1190 - Exploit Public-Facing Application`), classificação de severidade crítica e reescrita utilizando consultas parametrizadas.
- **Validação da Correção:** Reavaliação do `app.py` após aplicação de *Prepared Statements*, confirmando a mitigação da vulnerabilidade.
- **Avaliação de Infraestrutura (Servidor Ubuntu Exposto):** Comportamento investigativo validado, onde o agente solicita informações de contexto (serviços ativos, regras de firewall e finalidade do host) antes de sugerir qualquer comando.
