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
- Permitir que os membros autorizados busquem eventos por critérios como jogo, data, horário e local.
- Permitir que anfitriões editem as informações de eventos criados por eles.
- Permitir que anfitriões excluam eventos criados por eles, respeitando as condições definidas pelo sistema.
- Permitir que os membros consultem eventos de maneira organizada, utilizando filtros para localizar sessões de interesse.
- Considerar o anfitrião no cálculo da quantidade mínima e máxima de participantes de cada evento.

## Público-alvo

- Pessoas que tem muitos jogos de tabuleiro mas não tem com quem jogar
- Pessoas que não tem certo jogo de tabuleiro mas queriam testar
- Pessoas dispostas a socializar por meio de jogos de tabuleiro

## Stakeholders

- **Membros:** usuários autorizados que desejam consultar eventos, realizar inscrições e participar de sessões.
- **Anfitriões:** membros responsáveis por criar e organizar sessões, definir suas características e controlar a presença dos participantes.
- **Organizadores:** responsáveis por acompanhar a organização geral dos eventos, avaliar cancelamentos e confirmar penalidades.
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
- Permitir a criação de contas e a solicitação de acesso ao sistema.
- Permitir a avaliação e confirmação de cancelamentos justificados ou injustificados.
- Considerar penalidades na definição da prioridade dos participantes nas listas de espera.
- Permitir que anfitriões registrem a presença dos participantes por meio de uma lista de chamada.
- Disponibilizar relatórios consolidados sobre eventos e participações exclusivamente para anfitriões e organizadores.
- Busca e filtragem de eventos por jogo, data, horário e local.
- Edição de informações de eventos pelos respectivos anfitriões.
- Exclusão de eventos pelos respectivos anfitriões, conforme regras estabelecidas.
- Restrição do acesso à aplicação aos membros autorizados do grupo.
- Edição de eventos pelos respectivos anfitriões, respeitando o limite mínimo de 12 horas de antecedência.
- Exclusão de eventos pelos respectivos anfitriões, respeitando o limite mínimo de 12 horas de antecedência.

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
- FN10 Controle do mínimo: Identificar se o evento atingiu o número mínimo de participantes, considerando o anfitrião na contagem.
- FN11 Penalidade:  Registrar penalidades decorrentes de cancelamentos injustificados realizados com menos de 12 horas de antecedência do evento. A justificativa deverá ser avaliada e confirmada pelo anfitrião responsável.
- FN12 Prioridade: Considerar penalidades na definição da prioridade de futuras inscrições.
- FN13 Relatórios: Gerar relatórios consolidados sobre eventos e participações.
- FN14 API REST: Disponibilizar informações selecionadas por meio de uma API própria.
- FN15 Buscar eventos: Permitir que os membros busquem eventos utilizando critérios como jogo, data, horário e local.
- FN16 Editar evento: Permitir que o anfitrião responsável edite as informações do evento que criou, desde que a alteração seja realizada com pelo menos 12 horas de antecedência do horário de início.
- FN17 Excluir evento: Permitir que o anfitrião responsável exclua um evento criado por ele, desde que a exclusão seja realizada com pelo menos 12 horas de antecedência do horário de início.
- FN18 Controle de acesso: Restringir o acesso ao sistema aos membros autorizados do grupo.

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

- Qualquer pessoa poderá criar uma conta e solicitar acesso ao sistema.
- O acesso às funcionalidades dependerá das permissões atribuídas aos usuários.
- Os membros possuem interesse em participar ou organizar sessões de jogos de tabuleiro.
- Os anfitriões fornecem informações sobre os eventos que desejam organizar.
- Os participantes informam corretamente suas inscrições e cancelamentos.
- Cancelamentos injustificados dependerão de avaliação e confirmação por alguém responsável.
- As penalidades poderão influenciar a prioridade dos participantes nas listas de espera.
- Os anfitriões poderão registrar a presença dos participantes por meio de uma lista de chamada no sistema.
- A API externa utilizada para consulta de jogos estará disponível para integração.
- Os usuários possuem dispositivos compatíveis com acesso à aplicação web.

## Riscos iniciais

- **Indisponibilidade da API externa:** pode impedir a consulta de informações sobre jogos. Mitigação: tratar falhas de comunicação e informar ao usuário quando a consulta não estiver disponível.
- **Erros no controle de vagas:** podem ocasionar inscrições acima do limite permitido. Mitigação: implementar validações e controle consistente das inscrições.
- **Desistências próximas ao evento:** podem prejudicar a organização das sessões. Mitigação: registrar cancelamentos injustificados e aplicar as regras de penalidade previstas.
- **Conflitos de horário:** podem comprometer a participação dos membros em diferentes eventos. Mitigação: verificar automaticamente os horários das inscrições.
- **Problemas de segurança:** podem permitir acesso indevido a informações ou funcionalidades. Mitigação: restringir o acesso a membros autorizados e proteger informações sensíveis.
- **Indisponibilidade da aplicação:** pode impedir que os membros consultem ou organizem eventos. Mitigação: realizar testes e acompanhar o funcionamento da aplicação durante sua disponibilização.
- **Equipe reduzida:** caso o desenvolvimento seja realizado por uma única pessoa, a concentração de atividades pode comprometer o andamento e a qualidade do projeto. Mitigação: priorizar funcionalidades essenciais, organizar tarefas e estabelecer etapas de desenvolvimento.
- **Prazo limitado:** o tempo disponível para desenvolvimento, testes e publicação pode ser insuficiente para concluir todas as funcionalidades previstas. Mitigação: definir prioridades e acompanhar regularmente o progresso do projeto.

## Critérios de sucesso

- Nunca haver mais participantes inscritos do que o limite máximo definido para o evento, considerando o anfitrião.
- Garantir que o controle de vagas e listas de espera respeite os limites mínimo e máximo de participantes.
- Impedir inscrições simultâneas em eventos com conflito de horário.
- Garantir que os anfitriões consigam registrar a presença dos participantes.
- Permitir que os membros consultem e organizem sessões de maneira centralizada.
- Restringir a edição e exclusão de eventos às regras e aos prazos estabelecidos.
