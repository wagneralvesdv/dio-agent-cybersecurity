# DIO Agent Cybersecurity
Especialização defensiva do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), criado pela DIO. O objetivo é ensinar análise de vulnerabilidades por instruções Markdown, sem treinamento de modelo.
## Arquivos
- `skills/vulnerability-analysis/SKILL.md` e `README.md`: roteiro e explicação da skill.
- `agent/knowledge/security-basics.md`: fundamentos.
- `agent/persona.md` e `AGENTS.md`: integração com o agente original.
- `lab/app.py`, `lab/app_fixed.py`, `lab/test_login.py`: demonstração local e testes.
- `docs/validacao-cyber.md`: roteiro de evidências.
## Execução
Instale e configure o Hermes conforme https://hermes-agent.nousresearch.com/docs. Abra o terminal na raiz que contém AGENTS.md e execute `hermes`. Siga o roteiro de validação. Para os testes Python, execute `python -m unittest discover -s lab -v`.
## Melhoria
Relatório padronizado com impacto, probabilidade e severidade em matriz didática 3×3, correção e risco residual.
## Limites
Somente ambientes autorizados. O laboratório usa dados fictícios e não oferece serviço de rede. Parametrização mitiga a injeção nesse exemplo, mas não torna a autenticação pronta para produção: use hash de senhas adequado e controles adicionais. Validação funcional no Hermes concluída; capturas de tela devem ser adicionadas como evidências.
