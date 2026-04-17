# Função para testar conectividade com um host
def testar_conectividade(host, tentativas=3):
    print("Iniciando teste de conectividade...")

    # Loop para tentar conexão mais de uma vez
    for i in range(tentativas):
        print(f"Tentativa {i + 1} no host {host}")

        # Verifica se o host foi informado
        if host == "":
            print("Erro: host não informado")

        # Simula resposta do host
        resposta = ping_host(host)

        # Se houver resposta, informa sucesso
        if resposta = True:
            print("Conectividade OK")
            return True
        else
            print("Falha na conectividade")

    # Retorna falso se todas as tentativas falharem
    return false


# Função que simula um ping no host
def ping_host(host):
    # Lista de hosts acessíveis
    hosts_validos = ["8.8.8.8", "1.1.1.1", "google.com"]

    # Verifica se o host está na lista
    if host in hosts_validos
        return True
    else:
        return "False"


# Teste do sistema
resultado = testar_conectividade("8.8.8.8")
print("Resultado final:", resultado)
