# Mesa Aberta — MVP simples
Aplicação demonstrativa Django: eventos de jogos, inscrições/lista de espera, busca, presença, relatório imprimível, endpoint REST e consulta à BoardGameGeek.

## Requisitos
Python 3.10+ e internet para consulta externa. A API BoardGameGeek pode impor limites/indisponibilidade.

## Windows PowerShell
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Abra http://127.0.0.1:8000. Entre com usuário criado. Em `/admin/`, crie outras contas de membros (grupo fechado). Não é necessário cadastro público.

## Demonstração
1. Admin cria usuários de teste.
2. Entre como anfitrião e crie evento.
3. Entre com outro usuário e inscreva-se.
4. Teste busca, lotação/lista de espera e cancelamento.
5. Anfitrião marca presença; relatório em `/relatorio/` pode ser impresso/salvo PDF.
6. API JSON: `/api/eventos/` ou `/api/eventos/?jogo=carcassonne`.
7. Busca externa: `/jogos/?q=Catan`.

## Limitações deliberadas
MVP acadêmico local, sem fluxo de avaliação de cancelamento/penalidade completo, sem prioridade dinâmica na fila por penalidades, sem inscrição com aprovação e sem UI avançada. A exclusão/edição segue a janela de 12h. Para publicação, configure `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, `DJANGO_ALLOWED_HOSTS`, HTTPS, banco persistente e static files; SQLite é usado para demonstração local.
