# Casos de Uso

## Diagrama

![Diagrama de casos de uso](mesa_aberta.drawio.png)

# Casos de Uso

## UC01 – Consultar eventos

- **Atores:** Membro.
- **Objetivo:** Permitir que o membro visualize os eventos disponíveis para participação.
- **Pré-condições:** O membro deve estar autenticado no sistema.
- **Pós-condições:** Os eventos disponíveis são apresentados ao membro.

**Fluxo principal**

1. O membro acessa a funcionalidade de consulta de eventos.
2. O sistema busca os eventos disponíveis.
3. O sistema apresenta as informações dos eventos, incluindo jogo, data, horário, local e quantidade de participantes.
4. O membro visualiza os eventos disponíveis.

**Fluxos alternativos**

- O membro pode utilizar a funcionalidade de busca para localizar eventos específicos.

**Exceções**

- Não existem eventos disponíveis para consulta.
- O sistema apresenta uma mensagem informando que não há eventos disponíveis.

---

## UC02 – Buscar eventos

- **Atores:** Membro.
- **Objetivo:** Permitir que o membro encontre eventos utilizando critérios de busca.
- **Pré-condições:** O membro deve estar autenticado no sistema.
- **Pós-condições:** Os eventos que correspondem aos critérios informados são apresentados.

**Fluxo principal**

1. O membro acessa a funcionalidade de busca de eventos.
2. O sistema apresenta os critérios de busca disponíveis.
3. O membro informa os critérios desejados, como jogo, data, horário ou local.
4. O sistema realiza a busca.
5. O sistema apresenta os eventos correspondentes aos critérios informados.

**Fluxos alternativos**

- O membro pode realizar uma nova busca utilizando outros critérios.

**Exceções**

- Nenhum evento corresponde aos critérios informados.
- O sistema informa que não foram encontrados eventos.

---

## UC03 – Consultar informações do jogo

- **Atores:** Membro, API externa de jogos.
- **Objetivo:** Permitir que o membro consulte informações sobre determinado jogo de tabuleiro.
- **Pré-condições:** O membro deve estar autenticado no sistema.
- **Pós-condições:** As informações disponíveis sobre o jogo são apresentadas ao membro.

**Fluxo principal**

1. O membro acessa a consulta de informações do jogo.
2. O membro informa o nome do jogo desejado.
3. O sistema solicita as informações à API externa.
4. A API retorna os dados disponíveis sobre o jogo.

**Fluxos alternativos**

- O membro pode realizar uma nova consulta para outro jogo.

**Exceções**

- O jogo não é encontrado na API externa.
- A API externa está indisponível.
- O sistema informa que não foi possível obter as informações solicitadas.

---

## UC04 – Inscrever-se

- **Atores:** Membro.
- **Objetivo:** Permitir que um membro solicite participação em um evento de jogo de tabuleiro.
- **Pré-condições:** O membro deve estar autenticado e o evento deve estar disponível para inscrição.
- **Pós-condições:** O membro é inscrito no evento ou registrado na lista de espera, conforme a disponibilidade de vagas e as regras de prioridade.

**Fluxo principal**

1. O membro consulta os eventos disponíveis.
2. O membro seleciona o evento desejado.
3. O sistema verifica se o membro já possui inscrição em outro evento no mesmo horário.
4. O sistema verifica a disponibilidade de vagas.
5. Havendo vaga disponível, o sistema registra a inscrição do membro.
6. O sistema atualiza a quantidade de participantes.
7. O sistema informa ao membro que a inscrição foi realizada com sucesso.

**Fluxos alternativos**

- **4a.** Caso o evento esteja com todas as vagas preenchidas, o sistema oferece o registro na lista de espera.
- **4b.** O membro aceita entrar na lista de espera.
- **4c.** O sistema registra o membro na lista de espera, considerando os critérios de prioridade.
- **4d.** O sistema informa que o membro foi incluído na lista de espera.

**Exceções**

- O membro já está inscrito em outro evento que não tem término antes do começo desse novo evento que ele quer se inscrever. O sistema impede a inscrição.
- O evento não está mais disponível para inscrição.
- O sistema não consegue concluir o registro da inscrição e informa o ocorrido ao membro.
- A pessoa já está inscria nesse mesmo evento.

