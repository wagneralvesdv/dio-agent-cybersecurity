# DIO Agent Cybersecurity

Especialização defensiva do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), criado pela DIO. O objetivo é ensinar análise de vulnerabilidades por instruções Markdown, sem treinamento de modelo.

## Arquivos

- `skills/vulnerability-analysis/SKILL.md` e `README.md`: roteiro e explicação da skill.
- `agent/knowledge/security-basics.md`: fundamentos de segurança.
- `agent/persona.md` e `AGENTS.md`: integração da especialização com o agente original.
- `lab/app.py`, `lab/app_fixed.py`, `lab/test_login.py`: demonstração local de SQL Injection e testes.
- `docs/validacao-cyber.md`: roteiro de validação.
- `docs/evidencias/`: capturas de tela das etapas de análise, correção e planejamento de validação.

## Especialização

O agente foi configurado como mentor de cibersegurança defensiva. A skill `vulnerability-analysis` orienta o agente a confirmar autorização e contexto, separar evidências de hipóteses, avaliar impacto e probabilidade, priorizar correções e propor validações locais não destrutivas.

## Evidências

### 1. Diagnóstico da vulnerabilidade

O Hermes identificou a construção insegura da consulta SQL no laboratório, explicou a causa e contextualizou CWE-89 e MITRE ATT&CK sem afirmar que a exploração foi executada.

![Diagnóstico de SQL Injection](docs/evidencias/01-diagnostico-sqli.webp)

### 2. Correção proposta

A versão corrigida utiliza consulta parametrizada, mantendo os valores de usuário e senha separados da estrutura SQL.

![Correção com consulta parametrizada](docs/evidencias/02-correcao-sqli.png)

### 3. Plano de validação

O agente revisou a cobertura existente e propôs casos adicionais para usuário inexistente e entradas contendo aspas.

![Plano de validação](docs/evidencias/03-plano-validacao.webp)

### 4. Resultado dos testes

Na execução registrada do laboratório, os seis testes passaram e nenhum falhou (`Ran 6 tests ... OK`). Os casos cobrem login válido, senha incorreta, caracteres especiais, usuário inexistente, nome cadastrado com apóstrofo e senha com aspas.

O cenário de servidor Ubuntu também foi usado para verificar o comportamento de coleta de contexto: o Hermes perguntou primeiro sobre administração e autorização, sem recomendar comandos nem alterar arquivos.

## Como executar

1. Instale e configure o Hermes conforme a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Abra o terminal na raiz do repositório, onde está o `AGENTS.md`.
3. Execute `hermes`.
4. Para executar os testes do laboratório com Python, use:

```powershell
python -B -m unittest discover -s lab -p "test*.py" -v
```

## Melhoria implementada

Relatório padronizado com contexto e autorização, evidências, causa, impacto, probabilidade, severidade, correção, validação e risco residual. A matriz 3×3 é didática e não deve ser confundida com CVSS.

## Limites e segurança

Os testes devem ser realizados somente em ambientes próprios ou com autorização explícita. O laboratório usa dados fictícios e SQLite em memória; não oferece serviço de rede. A parametrização mitiga a injeção SQL demonstrada, mas não torna a autenticação pronta para produção. Um sistema real também precisa armazenar senhas com algoritmo apropriado de hashing, como Argon2id, e implementar controles adicionais.

As capturas documentam as etapas mostradas. O resultado de seis testes aprovados corresponde à execução registrada; as imagens não substituem a execução reproduzível dos testes.
