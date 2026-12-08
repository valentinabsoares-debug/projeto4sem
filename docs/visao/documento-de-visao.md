# Documento de Visão - Mesa Aberta

## Contexto e problema

O projeto consiste no desenvolvimento de um sistema web destinado à organização de sessões de jogos de tabuleiro entre membros de um grupo.

Atualmente, a organização dessas sessões pode ocorrer por meio de grupos de conversa, nos quais os participantes precisam informar manualmente seu interesse em participar de determinada sessão. Quando o número de pessoas é relativamente grande, esse processo pode gerar dificuldades para controlar as vagas disponíveis, organizar listas de espera, identificar desistências e verificar conflitos de horário entre participantes.

Também podem ocorrer situações em que uma mesma pessoa tenta participar de eventos que acontecem no mesmo horário, ou em que o número de interessados ultrapassa a capacidade da mesa. Além disso, desistências realizadas próximo ao horário do evento podem dificultar o preenchimento das vagas liberadas.

O sistema proposto busca centralizar essas informações e automatizar as principais regras de organização das sessões, permitindo que os membros visualizem os eventos disponíveis, realizem inscrições, acompanhem a ocupação das mesas e utilizem listas de espera quando necessário.

A aplicação também deverá considerar penalidades para participantes que confirmarem presença e cancelarem a participação de forma injustificada em situações próximas ao evento. A penalidade terá como objetivo reduzir desistências que prejudiquem a organização das mesas.

## Justificativa

A utilização de um sistema web permite centralizar as informações relacionadas às sessões de jogos de tabuleiro, reduzindo a necessidade de organização manual por meio de grupos de conversa.

Diferentemente do chat, o sistema possibilita controlar automaticamente a quantidade de participantes, as vagas disponíveis, as listas de espera e os conflitos de horário. Além disso, permite organizar inscrições e desistências de maneira estruturada, facilitando o acompanhamento dos eventos e reduzindo problemas relacionados à ultrapassagem do limite de participantes e à organização das sessões.

Dessa forma, a aplicação busca tornar o processo de organização mais eficiente, claro e acessível aos membros do grupo.

## Objetivos

Objetivo geral:
- Desenvolver uma aplicação web para auxiliar na organização de sessões de jogos de tabuleiro entre membros de um grupo, controlando eventos, inscrições, limites de participantes, listas de espera e conflitos de horário.

Objetivos específicos:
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

## Público-alvo

- Pessoas que tem muitos jogos de tabuleiro mas não tem com quem jogar
- Pessoas que não tem certo jogo de tabuleiro mas queriam testar
- Pessoas dispostas a socializar por meio de jogos de tabuleiro

## Stakeholders

- **Membros do grupo:** interessados em consultar eventos disponíveis, participar de sessões e conhecer novos jogos de tabuleiro.
- **Anfitriões:** responsáveis por propor e organizar sessões, definindo informações como jogo, data, horário, local e quantidade de participantes.
- **Organizadores do grupo:** interessados em manter a organização das sessões, controlar participantes, reduzir conflitos de horário e acompanhar penalidades.
- **Desenvolvedores:** responsáveis pela implementação, manutenção e disponibilização do sistema.

## Escopo

- Autenticação e acesso restrito a membros autorizados.
- Consulta aos eventos disponíveis.
- Criação de sessões por membros que desejem atuar como anfitriões.
- Definição do jogo, data, horário, local e limites de participantes.
- Consulta de informações sobre jogos por meio de API externa.
- Inscrição e cancelamento de participação em eventos.
- Controle automático de vagas disponíveis.
- Gerenciamento de listas de espera e promoção de participantes quando houver desistências.
- Verificação de conflitos de horário entre inscrições.
- Identificação do atingimento do número mínimo de participantes.
- Registro de penalidades por cancelamentos injustificados.
- Consideração de penalidades na prioridade de futuras inscrições.
- Geração de relatórios consolidados sobre eventos e participações.
- Disponibilização de informações selecionadas por meio de API REST.
- Interface responsiva para utilização em diferentes dispositivos.

## Itens fora do escopo

Custos de comida e decisões sobre o jogo depois que o grupo estiver reunido.

## Funcionalidades

- FN1 Autenticação: Permitir o acesso somente a membros autorizados.
- FN2 Consultar eventos: Exibir os eventos disponíveis para participação.
- FN3 Criar evento: Permitir que um anfitrião crie uma nova sessão.
- FN4 Consultar jogo: Buscar informações sobre o jogo por meio da API externa.
- FN5 Inscrever-se: Permitir que um participante solicite uma vaga em um evento.
- FN6 Cancelar inscrição: Permitir que um participante desista de sua participação.
- FN7 Lista de espera: Registrar interessados quando não houver vagas disponíveis.
- FN8 Controle de vagas: Impedir que o número máximo de participantes seja ultrapassado.
- FN9 Controle de conflito: Impedir inscrições em eventos que ocorram no mesmo horário.
- FN10 Controle do minímo: Identificar se o evento atingiu o número mínimo de participantes.
- FN11 Penalidade: Registrar penalidades decorrentes de cancelamentos injustificados.
- FN12 Prioridade: Considerar penalidades na prioridade de futuras inscrições.
- FN13 Relatórios: Gerar relatórios consolidados sobre eventos e participações.
- FN14 API REST: Disponibilizar informações selecionadas por meio de uma API própria.

## Restrições

- O backend deverá ser desenvolvido utilizando Python e Django.
- A aplicação deverá utilizar um banco de dados relacional.
- A API REST deverá ser implementada utilizando Django REST Framework ou tecnologia equivalente.
- A aplicação deverá ser publicada na Internet durante o período de avaliação.
- Informações sensíveis, senhas, tokens e chaves de API não poderão ser armazenados diretamente no repositório.
- Configurações sensíveis deverão ser fornecidas por variáveis de ambiente.
- O código deverá ser mantido em um repositório GitHub.
- Os diagramas e documentos deverão permanecer versionados no repositório.
- A aplicação deverá apresentar uma interface responsiva.

## Premissas

- Os participantes possuem acesso à Internet para utilizar a aplicação.
- Os usuários do sistema são membros autorizados do grupo.
- Os membros possuem interesse em participar ou organizar sessões de jogos de tabuleiro.
- Os anfitriões fornecem informações sobre os eventos que desejam organizar.
- Os participantes informam corretamente suas inscrições e cancelamentos.
- A API externa utilizada para consulta de jogos estará disponível para integração durante o desenvolvimento e utilização do sistema.
- Os usuários possuem dispositivos compatíveis com acesso à aplicação web.

## Riscos iniciais

- **Indisponibilidade da API externa:** pode impedir a consulta de informações sobre jogos. Mitigação: tratar falhas de comunicação e informar ao usuário quando a consulta não estiver disponível.
- **Erros no controle de vagas:** podem ocasionar inscrições acima do limite permitido. Mitigação: implementar validações e controle consistente das inscrições.
- **Desistências próximas ao evento:** podem prejudicar a organização das sessões. Mitigação: registrar cancelamentos injustificados e aplicar as regras de penalidade previstas.
- **Conflitos de horário:** podem comprometer a participação dos membros em diferentes eventos. Mitigação: verificar automaticamente os horários das inscrições.
- **Problemas de segurança:** podem permitir acesso indevido a informações ou funcionalidades. Mitigação: restringir o acesso a membros autorizados e proteger informações sensíveis.
- **Indisponibilidade da aplicação:** pode impedir que os membros consultem ou organizem eventos. Mitigação: realizar testes e acompanhar o funcionamento da aplicação durante sua disponibilização.

## Critérios de sucesso

- Nunca haver mais participantes inscritos do que o limite máximo definido para o evento.
- Reduzir a confusão na organização e divisão dos grupos.
- Garantir o controle adequado das vagas disponíveis e das listas de espera.
- Impedir inscrições simultâneas em eventos com conflito de horário.
- Permitir que os membros consultem e organizem sessões de maneira centralizada.
- Facilitar o acompanhamento dos eventos e das participações.

