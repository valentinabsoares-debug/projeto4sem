# Mesa Aberta

[![Status](https://img.shields.io/badge/status-[em_desenvolvimento]-yellow)]()
[![Versão](https://img.shields.io/badge/versão-[0.1.0]-blue)]()
[![Licença](https://img.shields.io/badge/licença-[acadêmica]-lightgrey)]()

**Instituição:** UniCEUB  
**Curso:** Ciência da Computação  
**Disciplina:** Desenvolvimento Web  
**Turma / Semestre:** 2026.4  
**Professor(a):** Felippe Pires Ferreira  
**Status do projeto:** [Protótipo / MVP / **Em desenvolvimento** / Concluído]

---

## Sumário

- [1. Descrição do projeto](#1-descrição-do-projeto)
- [2. Funcionalidades](#2-funcionalidades)
- [3. Demonstração](#3-demonstração)
- [4. Tecnologias utilizadas](#4-tecnologias-utilizadas)
- [5. Arquitetura](#5-arquitetura)
- [6. Organização dos diretórios](#6-organização-dos-diretórios)
- [7. Participantes](#7-participantes)
- [8. Como executar](#8-como-executar)
- [9. Configuração](#9-configuração)
- [10. Testes](#10-testes)
- [11. Uso de inteligência artificial](#11-uso-de-inteligência-artificial)
- [12. Contribuição e fluxo de trabalho](#12-contribuição-e-fluxo-de-trabalho)
- [13. Histórico de versões](#13-histórico-de-versões)
- [14. Limitações e próximos passos](#14-limitações-e-próximos-passos)
- [15. Licença, referências e contato](#15-licença-referências-e-contato)

---

## 1. Descrição do projeto

O projeto consiste no desenvolvimento de um sistema web destinado à organização de sessões de jogos de tabuleiro entre membros de um grupo.

Atualmente, a organização dessas sessões pode ocorrer por meio de grupos de conversa, nos quais os participantes precisam informar manualmente seu interesse em participar de determinada sessão. Quando o número de pessoas é relativamente grande, esse processo pode gerar dificuldades para controlar as vagas disponíveis, organizar listas de espera, identificar desistências e verificar conflitos de horário entre participantes.

Também podem ocorrer situações em que uma mesma pessoa tenta participar de eventos que acontecem no mesmo horário, ou em que o número de interessados ultrapassa a capacidade da mesa. Além disso, desistências realizadas próximo ao horário do evento podem dificultar o preenchimento das vagas liberadas.

O sistema proposto busca centralizar essas informações e automatizar as principais regras de organização das sessões, permitindo que os membros visualizem os eventos disponíveis, realizem inscrições, acompanhem a ocupação das mesas e utilizem listas de espera quando necessário.

A aplicação também deverá considerar penalidades para participantes que confirmarem presença e cancelarem a participação de forma injustificada em situações próximas ao evento. A penalidade terá como objetivo reduzir desistências que prejudiquem a organização das mesas.

### Objetivos

- **Objetivo geral:** Desenvolver uma aplicação web para auxiliar na organização de sessões de jogos de tabuleiro entre membros de um grupo, controlando eventos, inscrições, limites de participantes, listas de espera e conflitos de horário.
- **Objetivos específicos:**
  - Permitir que membros autorizados do grupo consultem os eventos disponíveis.
  - Permitir que um membro se ofereça como anfitrião e crie uma sessão de jogo.
  - Permitir a definição do jogo, data, horário, local e quantidade mínima e máxima de participantes.
  - Permitir que os participantes realizem e cancelem suas inscrições.
  - Controlar automaticamente o número de vagas disponíveis.
  - Criar e controlar uma lista de espera quando o limite máximo de participantes for atingido.
  - Promover participantes da lista de espera quando uma vaga for liberada.
  - Impedir que um participante se inscreva em eventos que ocorram no mesmo horário.
  - Verificar se o evento atingiu o número mínimo de participantes.
  - Registrar penalidades relacionadas a cancelamentos injustificados.
  - Considerar penalidades na definição de prioridade para futuras inscrições.
  - Disponibilizar informações sobre os jogos por meio da integração com uma API externa.
  - Disponibilizar uma interface responsiva e de fácil utilização.

### Público-alvo

- Pessoas que tem muitos jogos de tabuleiro mas não tem com quem jogar
- Pessoas que não tem certo jogo de tabuleiro mas queriam testar
- Pessoas dispostas a socializar por meio de jogos de tabuleiro

---

## 2. Funcionalidades

| Funcionalidade | Descrição | Status |
| --- | --- | --- |
| Autenticação | Permitir o acesso somente a membros autorizados. | [Implementada / Em andamento / Planejada] |
| Consultar eventos | Exibir os eventos disponíveis para participação. | [Implementada / Em andamento / Planejada] |
| Criar evento | Permitir que um anfitrião crie uma nova sessão. | [Implementada / Em andamento / Planejada] |
| Consultar jogo | Buscar informações sobre o jogo por meio da API externa. | [Implementada / Em andamento / Planejada] |
| Inscrever-se | Permitir que um participante solicite uma vaga em um evento. | [Implementada / Em andamento / Planejada] |
| Cancelar inscrição | Permitir que um participante desista de sua participação. | [Implementada / Em andamento / Planejada] |
| Lista de espera | Registrar interessados quando não houver vagas disponíveis. | [Implementada / Em andamento / Planejada] |
| Controle de vagas | Impedir que o número máximo de participantes seja ultrapassado. | [Implementada / Em andamento / Planejada] |
| Controle de conflito | Impedir inscrições em eventos que ocorram no mesmo horário. | [Implementada / Em andamento / Planejada] |
| Controle do minímo | Identificar se o evento atingiu o número mínimo de participantes. | [Implementada / Em andamento / Planejada] |
| Penalidade | Registrar penalidades decorrentes de cancelamentos injustificados. | [Implementada / Em andamento / Planejada] |
| Prioridade | Considerar penalidades na prioridade de futuras inscrições. | [Implementada / Em andamento / Planejada] |
| Relatórios | Gerar relatórios consolidados sobre eventos e participações. | [Implementada / Em andamento / Planejada] |
| API REST | Disponibilizar informações selecionadas por meio de uma API própria. | [Implementada / Em andamento / Planejada] |

### Requisitos não funcionais

- O backend deverá ser desenvolvido utilizando Python e Django.
- A aplicação deverá utilizar um banco de dados relacional.
- A API REST deverá ser implementada utilizando Django REST Framework ou tecnologia equivalente.
- A aplicação deverá ser publicada na Internet durante o período de avaliação.
- Informações sensíveis, senhas, tokens e chaves de API não poderão ser armazenados diretamente no repositório.
- Configurações sensíveis deverão ser fornecidas por variáveis de ambiente.
- O código deverá ser mantido em um repositório GitHub.
- Os diagramas e documentos deverão permanecer versionados no repositório.
- A aplicação deverá apresentar uma interface responsiva.

---

## 3. Demonstração

*Inclua capturas de tela, GIF ou link para vídeo. Coloque as imagens em `images/`.*

![Tela principal](images/[screenshot-principal].png)

| Tela | Descrição |
| --- | --- |
| [Login] | [Acesso ao sistema com e-mail e senha] |
| [Painel] | [Visão geral das reservas do dia] |

**Vídeo / protótipo:** [[link do video de demonstração]](https://drive.google.com/file/d/1Kiyr7gQ5C4smB6lFLyI4P0P8chzJoME9/view?usp=sharing)

---

## 4. Tecnologias utilizadas

*Informe as tecnologias de fato usadas no projeto. Remova as linhas que não se aplicarem.*

| Camada | Tecnologia | Versão |
| --- | --- | --- |
| Linguagem | Python | [Ex.: 3.12] |
| Frontend | HTML | [Ex.: 18] |
| Backend | Django,Django REST Framework | [Ex.: 3.x] |
| Banco de dados | SQLite | [Ex.: 16] |
| Testes | [Ex.: pytest, JUnit, Jest] | [Ex.: 8] |
| Infraestrutura | [Ex.: Docker, GitHub Actions] | — |
| Outras ferramentas | BoardGameGeek XML API | — |

---

## 5. Arquitetura

*Explique como o sistema está organizado: camadas, principais componentes e o fluxo entre eles. Inclua um diagrama no PDF de arquitetura ou de classes em `docs/` e descreva-o em texto.*

[Ex.: a solução segue uma arquitetura em camadas (apresentação, aplicação, domínio e persistência). O frontend consome uma API REST. O backend aplica as regras de negócio e persiste os dados no banco.]

```text
[Usuário] → [Interface / Frontend] → [API / Backend] → [Banco de dados]
```

**Decisões relevantes:**

- [Ex.: uso de API REST para separar cliente e servidor.]
- [Ex.: persistência relacional porque os dados possuem relacionamentos bem definidos.]

### Endpoints principais (quando houver API)

| Método | Rota | Descrição |
| --- | --- | --- |
| `POST` | `/api/[recurso]` | [Ex.: criar um registro] |
| `GET` | `/api/[recurso]` | [Ex.: listar registros] |
| `GET` | `/api/[recurso]/{id}` | [Ex.: obter um registro] |
| `PUT` | `/api/[recurso]/{id}` | [Ex.: atualizar um registro] |
| `DELETE` | `/api/[recurso]/{id}` | [Ex.: remover um registro] |

Documentação completa da API: [link para Swagger, Postman ou `docs/api.md`]

---

## 6. Organização dos diretórios

*Mantenha a árvore alinhada à estrutura real do repositório. Ajuste pastas conforme o tipo de projeto.*

```text
.
├── README.md                 # Documentação principal do projeto
├── .env.example              # Modelo de variáveis de ambiente (sem segredos)
├── docs/                     # Modelagem e demais artefatos técnicos (PDF)
│   ├── README.pdf            # Índice da pasta docs/
│   └── modelagem/
│       ├── casos-de-uso/
│       │   └── especificacoes-casos-de-uso.pdf
│       ├── classes/
│       │   └── diagrama-de-classes.pdf
│       └── banco-de-dados/
│           ├── diagrama-er.pdf
│           └── modelo-logico.pdf
├── images/                   # Figuras da documentação geral (ex.: política de IA)
├── src/                      # Código-fonte da aplicação
│   ├── frontend/             # Interface com o usuário (quando houver)
│   └── backend/              # Regras de negócio, API e acesso a dados (quando houver)
├── tests/                    # Testes automatizados
└── scripts/                  # Scripts auxiliares de setup, build ou deploy
```

| Diretório / arquivo | Função |
| --- | --- |
| `README.md` | Apresentação do projeto, objetivos, tecnologias e instruções de uso |
| `.env.example` | Lista das variáveis necessárias, sem credenciais reais |
| `docs/` | Artefatos de análise e modelagem em PDF |
| `docs/modelagem/` | Casos de uso, classes e modelo de dados (diagramas embutidos nos PDFs) |
| `images/` | Figuras da documentação geral do repositório (não usar para diagramas de modelagem) |
| `src/` | Código-fonte organizado por camada ou módulo |
| `tests/` | Casos de teste e evidências de verificação |
| `scripts/` | Automação de ambiente e execução |

---

## 7. Participantes

*Informe nome completo, função no grupo e, se houver, o identificador acadêmico (matrícula).*

| Nome | Matrícula | Função no projeto |
| --- | --- | --- |
| Valentina B. Soares | 22507363 | [Ex.: coordenação / backend / frontend / testes / documentação] |

**Professor(a) responsável:** Felippe Pires Ferreira

---

## 8. Como executar

*Preencha com os comandos reais do projeto para que outra pessoa consiga reproduzir o ambiente.*

### Pré-requisitos

- Python 3.10 ou superior.
- Conexão com a Internet para consulta à API externa.

### Instalação e execução

Clone o repositório:

```bash
git clone https://github.com/valentinabsoares-debug/projeto4sem.git
cd projeto4sem
```

Crie e ative o ambiente virtual:

```bash
py -m venv .venv
.venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Configure o banco de dados:

```bash
python manage.py migrate
```

Crie um usuário administrador:

```bash
python manage.py createsuperuser
```

Inicie o servidor:

```bash
python manage.py runserver
```

Acesse:

http://127.0.0.1:8000

**Acesso local:** [Ex.: http://localhost:3000]

## Administração

O painel administrativo está disponível em:

http://127.0.0.1:8000/admin/

Entre com o usuário criado pelo comando `createsuperuser`.

Por meio do painel, é possível cadastrar usuários de demonstração para testar a aplicação.

## API

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/api/eventos/` | Lista eventos em JSON |
| GET | `/api/eventos/?jogo=nome` | Busca eventos pelo nome do jogo |
---

## 9. Configuração

*Liste as variáveis de ambiente usadas pelo sistema. Nunca publique senhas, tokens ou chaves neste arquivo.*

| Variável | Obrigatória | Descrição | Exemplo |
| --- | --- | --- | --- |
| `PORT` | Sim | Porta da aplicação | `3000` |
| `DATABASE_URL` | Sim | Conexão com o banco | `postgresql://user:senha@localhost:5432/app` |
| `SECRET_KEY` | Sim | Chave de sessão / JWT | `[gerar localmente]` |

Credenciais reais devem ficar apenas no arquivo `.env` (não versionado).

---

## 10. Testes

*Descreva como executar os testes e o que eles cobrem.*

```bash
[comando para executar os testes]
```

| Tipo | Ferramenta | O que verifica |
| --- | --- | --- |
| Unitários | [Ex.: pytest / JUnit / Jest] | [Ex.: regras de negócio isoladas] |
| Integração | [Ex.: ...] | [Ex.: API e banco de dados] |
| Manuais | [Ex.: checklist em `docs/`] | [Ex.: fluxos principais da interface] |

**Cobertura atual:** [Ex.: 70% / não medida]

---

## 11. Uso de inteligência artificial

Este repositório segue a política de uso de IA da disciplina (semáforo pedagógico):

![Política de uso de IA — semáforo](images/semaforo.png)

| Situação | Significado |
| --- | --- |
| **Vermelho — uso proibido** | Atividades de autonomia intelectual (ex.: provas presenciais sem consulta). |
| **Amarelo — uso limitado** | IA pode ser ferramenta auxiliar, desde que haja declaração de uso. |
| **Verde — uso permitido** | Uso livre ao longo da atividade acadêmica. |

### Declaração de uso

*Preencha de forma honesta. Se não houve uso de IA, declare explicitamente.*

- **Houve uso de IA neste projeto?** [**Sim** / Não]
- **Ferramentas utilizadas:** ChatGPT, Claude
- **Finalidade:** Revisão de texto, esclarecimento de dúvidas, localizar erros nos códigos, esqueleto dos arquivos
- **O que NÃO foi delegado à IA:** Definição do problema, modelagem, implementação das regras de negócio, testes finais
- Tentei fazer o que consegui sozinha, contei com o auxilio da IA para minimizar o tempo. Ainda nao consegui entregar tudo mas priorizei o que julguei mais importante

---

## 12. Contribuição e fluxo de trabalho

*Padronize o trabalho em equipe. Ajuste as regras ao combinado da disciplina.*

### Branches

- `main` — versão estável para avaliação
- `develop` — integração do grupo *(opcional)*
- `feat/[nome]` — nova funcionalidade
- `fix/[nome]` — correção de defeito
- `docs/[nome]` — alterações só de documentação

### Commits

Use mensagens curtas e no imperativo, por exemplo:

- `feat: adiciona cadastro de reservas`
- `fix: corrige validação de data`
- `docs: atualiza instruções de execução`

### Passos sugeridos

1. Criar uma branch a partir de `main`.
2. Implementar e testar localmente.
3. Abrir um *pull request* / *merge request* para revisão do grupo.
4. Só então integrar à branch principal.

**Issues e quadro de tarefas:** [link do GitHub Projects, Trello ou similar]

---

## 13. Histórico de versões

*Registre entregas relevantes (sprints, checkpoints ou versões avaliadas).*

| Versão | Data | Descrição |
| --- | --- | --- |
| `?.?.?` | [2026-12-08] | versão final pois cheguei no limite de tempo |
| `?.?.?` | [AAAA-MM-DD] | não marquei os checkpoints, fiz correndo com tentativa e erro ate chegar numa versão final executável |
| `?.?.?` | [AAAA-MM-DD] | não marquei os checkpoints, fiz correndo com tentativa e erro ate chegar numa versão final executável |
| `?.?.?` | [AAAA-MM-DD] | não marquei os checkpoints, fiz correndo com tentativa e erro ate chegar numa versão final executável |
| `?.?.?` | [AAAA-MM-DD] | não marquei os checkpoints, fiz correndo com tentativa e erro ate chegar numa versão final executável |
| `?.?.?` | [AAAA-MM-DD] | não marquei os checkpoints, fiz correndo com tentativa e erro ate chegar numa versão final executável |


---

## 14. Limitações e próximos passos

### Problemas conhecidos

- O sistema não possui implementação completa de avaliação de justificativas e aplicação de penalidades.
- A prioridade da lista de espera por penalidades não está completamente implementada.
- Não existe fluxo de solicitação de acesso; os usuários são cadastrados administrativamente.
- Os relatórios são simples e podem ser impressos pelo navegador.
- A consulta à BoardGameGeek depende da disponibilidade da API externa.
- A aplicação foi preparada para demonstração local, não para produção.

## Segurança

- Não versionar o banco de dados local (`db.sqlite3`).
- Não versionar o ambiente virtual (`.venv`).
- Não armazenar senhas, tokens ou chaves de API no repositório.
- Configurações sensíveis devem ser fornecidas por variáveis de ambiente.

### Roadmap

- [ ] [Ex.: autenticação com dois fatores]
- [ ] [Ex.: exportação de relatórios em CSV]
- [ ] [Ex.: implantação em ambiente de homologação]

---

## 15. Licença, referências e contato

**Licença:** Uso exclusivamente acadêmico

Projeto desenvolvido para fins acadêmicos no âmbito da disciplina de Desenvolvimento Web do UniCEUB.

Este material destina-se a fins educacionais. Verifique com a disciplina se o código pode ser reutilizado fora do curso.

### Documentação complementar

- Índice da pasta `docs/`: [`docs/README.pdf`](docs/README.pdf)
- Casos de uso (diagrama + especificações): [`docs/casos-de-uso/mesa_aberta.drawio.png`](docs/casos-de-uso/mesa_aberta.drawio.png)
- Diagrama de classes: [`docs/modelagem/classes/diagrama-de-classes.pdf`](docs/diagrama-de-classes/diagrama-de-classes.pdf)
- Modelo conceitual (ER): [`docs/modelagem/banco-de-dados/diagrama-er.pdf`](docs/banco-de-dados/diagrama-er-conceitual.png)
- Modelo lógico: [`docs/modelagem/banco-de-dados/modelo-logico.pdf`](docs/banco-de-dados/diagrama-modelo-logico.png)
- Apresentação: [`docs/apresentacao.pdf`](docs/)

### Referências

- [Autor. Título. Ano. URL ou dados bibliográficos.]
- [Documentação oficial da tecnologia X.]

### Contato

Dúvidas sobre o projeto: valentina.bsoares@sempreceub.com

**Agradecimentos:** Professor(a): Fellipe Pires Ferreira, materiais da disciplina de Desenvolvimento Web
