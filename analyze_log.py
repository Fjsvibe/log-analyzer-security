import os
import re
import csv
from collections import Counter

def analyze_log(log_file):
    """Analisa um arquivo de log para identificar tentativas de login mal-sucedidas."""
    if not os.path.exists(log_file):
        print(f"Erro: Arquivo {log_file} não encontrado.")
        return

    ip_attempts = Counter()
    ip_pattern = r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}'

    try:
        with open(log_file, 'r') as file:
            for line in file:
                if "failed login" in line.lower():
                    ip = re.search(ip_pattern, line)
                    if ip:
                        ip_attempts[ip.group()] += 1

        if not ip_attempts:
            print("Nenhuma tentativa de login mal-sucedida encontrada.")
            return

        print("Análise de Logs - Tentativas de Login Mal-Sucedidas:")
        for ip, count in ip_attempts.items():
            print(f"IP {ip}: {count} tentativas mal-sucedidas")

        threshold = 2
        suspicious_ips = {ip: count for ip, count in ip_attempts.items() if count > threshold}
        if suspicious_ips:
            print(f"\nIPs suspeitos (mais de {threshold} tentativas):")
            for ip in suspicious_ips:
                print(f"IP {ip}")
        else:
            print(f"\nNenhum IP com mais de {threshold} tentativas encontrado.")

        save_report(ip_attempts)

    except Exception as e:
        print(f"Erro ao processar o arquivo: {e}")

def save_report(ip_attempts, output_file="report.csv"):
    """Salva os resultados da análise em um arquivo CSV."""
    with open(output_file, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["IP", "Tentativas"])
        for ip, count in ip_attempts.items():
            writer.writerow([ip, count])
    print(f"Relatório salvo em {output_file}")

if __name__ == "__main__":
    log_file = "server.log"
    analyze_log(log_file)
