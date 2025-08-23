# log-analyzer-security
Um projeto simples para analisar logs de servidores e identificar tentativas de login mal-sucedidas, destacando IPs suspeitos. Desenvolvido em Python, este projeto simula uma tarefa comum em segurança da informação, como a detecção de possíveis ataques de força bruta por meio da análise de logs.

## Funcionalidades
- Conta tentativas de login mal-sucedidas por endereço IP.
- Identifica IPs suspeitos (mais de 2 tentativas de login mal-sucedidas).
- Exporta relatórios de tentativas para um arquivo CSV (`report.csv`).

## Como usar
1. Crie um arquivo `server.log` com logs no formato:
   ```
   2025-08-22 10:00:00 Failed login from 192.168.1.10
   2025-08-22 10:01:00 Failed login from 192.168.1.10
   2025-08-22 10:02:00 Failed login from 192.168.1.20
   2025-08-22 10:03:00 Failed login from 192.168.1.10
   ```
2. Execute o script no Termux ou outro ambiente Python:
   ```bash
   python analyze_log.py
   ```

## Requisitos
- Python 3.x

## Exemplo de saída
Ao executar o script com o `server.log` acima, a saída será:
```
Análise de Logs - Tentativas de Login Mal-Sucedidas:
IP 192.168.1.10: 3 tentativas mal-sucedidas
IP 192.168.1.20: 1 tentativas mal-sucedidas

IPs suspeitos (mais de 2 tentativas):
IP 192.168.1.10
Relatório salvo em report.csv
```

O arquivo `report.csv` gerado terá o seguinte conteúdo:
```
IP,Tentativas
192.168.1.10,3
192.168.1.20,1
```

## Instalação
1. Clone o repositório:
git clone https://github.com/Fjsvibe/log-analyzer-security.git
   
cd log-analyzer-security
2. Crie um arquivo `server.log` com logs no formato especificado.

2025-08-22 10:00:00 Failed login from 192.168.1.10
   2025-08-22 10:01:00 Failed login from 192.168.1.10
   2025-08-22 10:02:00 Failed login from 192.168.1.20
   2025-08-22 10:03:00 Failed login from 192.168.1.10

3. Execute o script:
   ```
   python analyze_log.py
   ```
## Tecnologias utilizadas
- Python
- Expressões regulares (Regex) para extração de IPs
- Biblioteca `csv` para exportação de relatórios
- Git para controle de versão

## Próximos passos
- Adicionar filtragem por intervalo de datas para analisar logs em períodos específicos.
- Criar uma interface web (ex.: com Flask) para visualização interativa dos resultados.
- Implementar gráficos (ex.: com Chart.js) para visualizar tentativas por IP.
- Integrar com ferramentas de monitoramento em tempo real.

## Contribuição
Sinta-se à vontade para abrir issues ou pull requests com sugestões de melhorias ou novas funcionalidades!

## Sobre
Este projeto foi desenvolvido como parte do meu aprendizado em segurança da informação, com foco em análise de logs e automação. É ideal para demonstrar habilidades práticas em Python e cibersegurança, como a identificação de padrões suspeitos em logs de servidores.

---

**Autor**: [Flavio Jean]  
**GitHub**: [https://github.com/Fjsvibe] 
**Linkedin**: [https://www.linkedin.com/in/flavio-jean-da-silva-40abb319a]


---
