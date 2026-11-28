# Workflow Automation

Sistema de automação e monitoramento de processos corporativos, desenvolvido com apoio de inteligência artificial a partir de necessidades reais de um ambiente empresarial. Sistema já em produção no IIS da empresa.

> Repositório de portfólio com versão demonstrativa independente e dados fictícios, atualmente em preparação.

## Contexto e objetivo

O projeto surgiu da necessidade de facilitar o acompanhamento de demandas e prazos contratuais por uma equipe de SLA.

O processo envolvia consultas recorrentes a ferramentas de BI, controles manuais e acompanhamento de mudanças de situação, gerando atividades repetitivas e retrabalho.

O objetivo foi desenvolver uma solução capaz de automatizar essas atividades, centralizar informações e auxiliar a equipe na identificação de demandas que necessitam de atenção.

## Funcionalidades do projeto corporativo

- Automação de consultas ao BI da empresa utilizando Python e Playwright.
- Coleta, tratamento e atualização periódica de informações.
- Monitoramento de demandas, situações e prazos contratuais.
- Aplicação de regras de negócio conforme diferentes cenários operacionais.
- Identificação de mudanças de situação.
- Centralização de informações em uma interface web.
- Registro e persistência de informações compartilhadas.
- Organização de demandas por etapas, situações e prioridades.
- Mecanismos de validação, backup e integridade dos dados.

### Alertas personalizados

O projeto também contempla um módulo de alertas de vencimento, desenvolvido para permitir:

- Configuração da antecedência das notificações.
- Alertas diretamente na interface do sistema.
- Notificações por e-mail.
- Cadastro de múltiplos destinatários.
- Persistência das configurações de alertas.

A disponibilidade dessas funcionalidades na versão demonstrativa será documentada conforme sua implementação e validação.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Backend, automações e processamento de dados |
| Playwright | Automação de consultas e interação com o BI |
| SQLite | Persistência de informações e configurações |
| SQL | Consultas e gerenciamento de dados |
| HTML | Estrutura da interface |
| CSS | Estilização e organização visual |
| JavaScript | Interatividade e comunicação com o backend |
| JSON | Estruturação e atualização de dados |
| API REST | Comunicação entre os componentes |
| Windows Server | Ambiente corporativo de execução |
| IIS | Hospedagem da aplicação corporativa |
| HTTPS | Segurança na comunicação |
| Git e GitHub | Versionamento da demonstração |

## Arquitetura

O sistema corporativo foi estruturado em componentes responsáveis pela coleta, processamento, armazenamento e apresentação das informações.

1. O robô automatiza as consultas ao BI da empresa utilizando Python e Playwright.
2. Os dados coletados são processados e submetidos às regras de negócio.
3. As informações são estruturadas e disponibilizadas para a aplicação.
4. O SQLite mantém os registros e configurações compartilhadas.
5. A API realiza a comunicação entre o backend e a interface.
6. O frontend apresenta as demandas, situações e prazos aos usuários.

O módulo de notificações complementa esse fluxo com alertas personalizados.

## Utilização de inteligência artificial

A inteligência artificial teve um papel importante durante o desenvolvimento do projeto, principalmente no aprendizado de novas tecnologias e na resolução de problemas técnicos.

Utilizei ferramentas de IA para:

- Estruturar a arquitetura da solução.
- Explorar alternativas de automação.
- Desenvolver e aprimorar códigos.
- Investigar erros de execução e integração.
- Interpretar logs e identificar possíveis causas de falhas.
- Revisar regras de negócio e cenários operacionais.
- Elaborar testes e mecanismos de validação.
- Aprimorar a segurança e a estabilidade da aplicação.

O processo envolveu testes, análise dos resultados, identificação de inconsistências e ajustes contínuos conforme as necessidades reais dos usuários.

## Principais desafios técnicos

Durante o desenvolvimento, enfrentei desafios relacionados a:

- Autenticação e gerenciamento de sessões em ferramentas de BI.
- Automação de interfaces e aplicação de filtros.
- Tratamento de diferentes regras de negócio.
- Execução automatizada em ambiente corporativo.
- Persistência e compartilhamento de informações.
- Prevenção de inconsistências durante atualizações.
- Proteção de credenciais e arquivos internos.
- Manutenção da estabilidade da aplicação durante sua evolução.

## Segurança e confiabilidade

O desenvolvimento também envolveu preocupações com a segurança das informações e a continuidade da operação.

- Proteção de credenciais e configurações privadas.
- Restrição de acesso a arquivos internos.
- Validação de dados antes da publicação.
- Verificações de integridade.
- Backups e mecanismos de recuperação.
- Registro de logs para diagnóstico de falhas.

## Impacto operacional

A solução foi desenvolvida para auxiliar a equipe de SLA em suas atividades diárias, automatizando consultas, reduzindo controles manuais e facilitando o acompanhamento de demandas e prazos.

Entre os principais objetivos estão:

- Redução de retrabalho.
- Maior produtividade operacional.
- Centralização de informações.
- Redução da dependência de consultas manuais.
- Melhoria no acompanhamento de prazos.
- Identificação antecipada de demandas que necessitam de atenção.

Os ganhos quantitativos de produtividade ainda não são apresentados neste repositório.

## Minha participação

Participei da identificação do problema, levantamento de necessidades, desenvolvimento do frontend e backend, construção das automações, testes, implantação e manutenção da solução, conciliando essas atividades com minhas responsabilidades no setor de SLA.

## Demonstração

A versão demonstrativa será disponibilizada neste repositório com códigos independentes, dados fictícios, imagens e documentação de execução.

## Privacidade

Este repositório tem finalidade educacional e de portfólio profissional.

Não contém dados reais de clientes, credenciais, informações confidenciais ou códigos proprietários do ambiente corporativo.
