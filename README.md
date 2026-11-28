# Workflow Automation

Projeto de portfólio sobre automação de processos corporativos, monitoramento de demandas e alertas de vencimento, desenvolvido com apoio de inteligência artificial.

O projeto corporativo que motivou esta demonstração está em produção no IIS da empresa, conforme minha experiência profissional. **Este repositório é uma implementação independente para demonstração**, com dados fictícios e execução local. Não é o código da aplicação corporativa.

## Contexto e objetivo

O trabalho surgiu da necessidade de auxiliar uma equipe de SLA no acompanhamento de demandas e prazos contratuais. Consultas recorrentes ao BI e controles manuais exigiam tempo e geravam retrabalho. A solução corporativa busca automatizar a coleta, centralizar informações e facilitar o acompanhamento operacional.

## Demonstração funcional

- Robô Python/Playwright que acessa uma página de BI fictícia, aplica filtros e extrai registros HTML.
- Validação de registros antes da publicação transacional em SQLite.
- Detecção e histórico de alterações de situação.
- Dashboard com indicadores, pesquisa e filtros de prazo.
- Alertas por demanda, com antecedência configurável e múltiplos destinatários fictícios.
- Notificações na interface e caixa de saída de e-mail **simulada**, sem envio SMTP.
- Prevenção de notificações duplicadas por regra e data de vencimento.
- Cenário de coleta incompleta para demonstrar preservação do estado anterior.

![Painel demonstrativo](docs/dashboard.png)

*Captura da interface renderizada em navegador com registros sintéticos de teste.*

## Arquitetura da demonstração

```mermaid
flowchart LR
    A[BI local fictício] --> B[Python + Playwright]
    B --> C[Validação]
    C --> D[(SQLite)]
    D --> E[API HTTP local]
    E --> F[Dashboard web]
    D --> G[Motor de alertas]
    G --> D
```

| Tecnologia | Uso nesta demonstração |
|---|---|
| Python | API HTTP local, robô e processamento |
| Playwright | Navegação e extração de dados do BI simulado |
| SQLite | Demandas, regras, alertas e histórico |
| HTML, CSS, JavaScript | Interface web e integração com a API |
| Git e GitHub | Versionamento e documentação |

No projeto corporativo, a hospedagem é feita em Windows Server/IIS com HTTPS, com regras operacionais específicas, configurações privadas e mecanismos de backup e integridade. Esses componentes não são reproduzidos integralmente nesta demonstração.

## Como executar

Pré-requisitos: Python 3.10 ou superior e acesso à internet na instalação inicial das dependências.

```bash
python -m venv .venv
```

No Windows (PowerShell), sem necessidade de ativar o ambiente:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe app.py
```

No Linux/macOS:

```bash
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m playwright install chromium
.venv/bin/python app.py
```

Abra http://127.0.0.1:8765 no navegador. O servidor escuta somente na interface local. A base SQLite é criada automaticamente em `runtime/`.

### Roteiro de teste

1. Selecione **Coleta padrão** e clique em **Executar robô**. Devem aparecer oito demandas fictícias.
2. Configure um alerta no sistema para uma demanda próxima do vencimento, com antecedência de três dias.
3. Configure outro alerta por e-mail usando `equipe@example.com`. A notificação aparecerá na caixa de saída simulada.
4. Clique em **Verificar alertas** novamente: a mesma regra não deve gerar outra notificação para o mesmo prazo.
5. Escolha **Simular mudança de situação** e execute o robô. O histórico registrará a mudança de DEMO-101.
6. Escolha **Simular coleta incompleta**. A coleta deve ser rejeitada e os registros anteriores preservados.

Também é possível executar o robô pelo terminal enquanto `app.py` estiver em execução:

```bash
python run_collection.py --scenario 0
```

O comando pode ser chamado por um agendador externo; nenhum agendamento permanente é configurado automaticamente por este repositório.

## Testes

```bash
python -m unittest discover -s tests -v
```

Os testes cobrem validação de dados, mudanças de situação, prevenção de alertas duplicados, regras de vencimento e validação de destinatários fictícios.

Na preparação do pacote, os quatro testes unitários passaram; a extração HTML via Playwright e os filtros da interface também foram verificados separadamente com fixtures locais. O ambiente de preparação bloqueou a navegação do Chromium para o servidor HTTP local, portanto a execução completa via navegador/API precisa ser validada em uma máquina sem essa restrição.

## Utilização de inteligência artificial

No desenvolvimento corporativo, utilizei IA como ferramenta de apoio à construção de soluções, exploração de alternativas, aprendizado de tecnologias, investigação de erros, interpretação de logs e revisão de código. A validação das soluções dependeu de testes e acompanhamento das necessidades dos usuários.

A demonstração deste repositório foi reconstruída com assistência do ChatGPT para representar conceitos do projeto corporativo. A automação executada pelo robô é baseada em código e regras determinísticas, não em um modelo de linguagem em tempo de execução.

## Desafios e decisões técnicas

O projeto corporativo envolveu autenticação em ferramentas de BI, aplicação de filtros, tratamento de regras de negócio, execução em servidor e preservação da integridade das informações. Nesta demonstração, o BI local elimina a necessidade de credenciais externas; a validação antes da gravação reduz o risco de publicar uma coleta incompleta; e o SQLite permite persistência simples dos dados e das configurações de alertas.

## Impacto e participação

Minha atuação no projeto corporativo incluiu identificação de necessidades, desenvolvimento, automação, testes, implantação e manutenção, conciliando essas atividades com minhas responsabilidades no setor de SLA. O objetivo foi reduzir atividades manuais e retrabalho, centralizar informações e auxiliar a equipe no acompanhamento de prazos. Não apresento estimativas quantitativas de ganho de produtividade sem medições verificadas.

## Limitações e privacidade

- O BI, as demandas e os destinatários são fictícios. Não existe integração com o ambiente corporativo.
- A caixa de e-mail é simulada; não há envio real.
- A demo é local e não possui autenticação multiusuário, integração IIS/HTTPS, agendamento permanente ou política automatizada de backup; não deve ser implantada como serviço público.
- Os prazos sintéticos são relativos ao dia da coleta. A deduplicação usa uma regra e uma data de vencimento, não representa toda a lógica corporativa.
- Nenhum código proprietário, dado de cliente, credencial ou configuração do servidor corporativo é incluído.
