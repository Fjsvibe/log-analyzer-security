# log-analyzer-security
Um projeto em Python para analisar logs de servidores, identificar tentativas de login mal-sucedidas e destacar IPs suspeitos, simulando uma tarefa comum em segurança da informação, como a detecção de ataques de força bruta. Inclui uma interface web com Flask para visualização interativa e suporte a automação via crontab.

## Funcionalidades
- Conta tentativas de login mal-sucedidas por endereço IP.
- Identifica IPs suspeitos (mais de 2 tentativas de login mal-sucedidas).
- Suporta filtragem de logs por intervalo de datas (`start_date` e `end_date`).
- Exporta relatórios para um arquivo CSV (`report.csv`).
- Interface web com Flask para visualização dos resultados.
- Automação via crontab para análise periódica dos logs.

## Requisitos
- Python 3.x
- Flask (para a interface web)
- cronie (para automação com crontab no Termux)
- Git (para clonar o repositório)

## Instalação
1. Clone o repositório:
   ```bash
   git clone https://github.com/Fjsvibe/log-analyzer-security.git ```

 Em seguida:
```
cd log-analyzer-security
```
Instale as dependências:
```
pip install flask pkg install cronie # No Termux
```
Crie um arquivo server.log no diretório do projeto com logs no formato:

2025-08-22 10:00:00 Failed login from 192.168.1.10 2025-08-22 10:01:00 Failed login from 192.168.1.10 2025-08-22 10:02:00 Failed login from 192.168.1.20 2025-08-22 10:03:00 Failed login from 192.168.1.10

Como usar

1. Executar o script de análise

Rode o script analyze_log.py para analisar o server.log:
```
python analyze_log.py
```
Ou, com filtragem por datas (substitua pelas datas desejadas):
```
python analyze_log.py /data/data/com.termux/files/home/log-analyzer-security/server.log 2025-08-22 2025-08-24
```
Saída: Gera um relatório no terminal e um arquivo report.csv:

Análise de Logs - Tentativas de Login Mal-Sucedidas: IP 192.168.1.10: 3 tentativas mal-sucedidas IP 192.168.1.20: 1 tentativas mal-sucedidas IPs suspeitos (mais de 2 tentativas): IP 192.168.1.10 Relatório salvo em report.csv

O arquivo report.csv terá:

IP,Tentativas 192.168.1.10,3 192.168.1.20,1

2. Acessar a interface web

Inicie o servidor Flask:
```
python app.py
```
Acesse no navegador:

No dispositivo local: http://127.0.0.1:5000

Em outro dispositivo na mesma rede: http://<seu-ip>:5000 (descubra o IP com ifconfig).

A interface exibe os IPs, tentativas de login e IPs suspeitos em uma página web.

3. Configurar automação com crontab (Termux)

Para analisar o server.log automaticamente:
1.Inicie o serviço crond:
```
crond termux-wake-lock
```
2. Edite o crontab:
```
crontab -e
```
Adicione (para rodar a cada 5 minutos) copie e cole
(utilize vim se der erro pelo nano) :
```
*/5 * * * * /data/data/com.termux/files/usr/bin/python /data/data/com.termux/files/home/log-analyzer-security/analyze_log.py >> /data/data/com.termux/files/home/log-analyzer-security/logs/log_output.txt 2>&1
```
Salve e saia (no Vim: Esc, :wq, Enter).

3. Verifique o crontab:
```
crontab -l
```
4. Monitore o log:
```
cat /data/data/com.termux/files/home/log-analyzer-security/logs/log_output.txt
```
Tecnologias utilizadas

Python

Expressões regulares (Regex) para extração de IPs

Biblioteca csv para exportação de relatórios

Flask para a interface web

cronie para automação com crontab

Git para controle de versão

Próximos passos

Implementar gráficos (ex.: com Chart.js) para visualizar tentativas por IP.

Integrar com ferramentas de monitoramento em tempo real (ex.: notificações via Telegram).

Contribuição

Sinta-se à vontade para abrir issues ou pull requests com sugestões de melhorias ou novas funcionalidades!

Sobre

Este projeto foi desenvolvido como parte do meu aprendizado em segurança da informação, com foco em análise de logs e automação. É ideal para demonstrar habilidades práticas em Python e cibersegurança, como a identificação de padrões suspeitos em logs de servidores.


---

**Autor**: [Flavio Jean]  
**GitHub**: [https://github.com/Fjsvibe] 
**Linkedin**: [https://www.linkedin.com/in/flavio-jean-da-silva-40abb319a]


---
