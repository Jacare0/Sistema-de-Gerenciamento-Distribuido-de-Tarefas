import Pyro5.api
import Pyro5.errors

def get_server_proxy():
    """Localiza o NS e obtém o proxy para o servidor de cálculo."""
    try:
        ns = Pyro5.api.locate_ns()
    except Pyro5.errors.NamingError:
        print("Erro: Não foi possível localizar o Name Server (NS).")
        print("Verifique se o 'pyro5-ns' está rodando E acessível na rede.")
        print("Dica: Defina 'PYRO_NS_HOST=<ip_do_name_server>'")
        return None

    try:
        uri = ns.lookup("example.calculus.worker")
    except Pyro5.errors.NamingError:
        print("Erro: Não foi possível encontrar 'example.calculus.worker' no NS.")
        print("Verifique se o 'server.py' está rodando.")
        return None
        
    print(f"Servidor encontrado: {uri}")
    return Pyro5.api.Proxy(uri)

def run_derivative_task(proxy):
    """Pede inputs para a derivada e chama o servidor."""
    print("\n--- Calcular Derivada ---")
    expr_str = input("Digite a expressão (ex: x**3 + sin(y)): ")
    var_str = input("Digite a variável (ex: x): ")
    
    try:
        print("Cliente: Solicitando derivada ao servidor...")
        result = proxy.calculate_derivative(expr_str, var_str)
        print("\n*** Resultado do Servidor ***")
        print(f"A derivada de ({expr_str}) em relação a {var_str} é:")
        print(f"==> {result}")
        print("*****************************\n")
        
    except Exception as e:
        print(f"\nErro na chamada remota: {e}\n")

def run_integral_task(proxy):
    """Pede inputs para a integral e chama o servidor."""
    print("\n--- Calcular Integral ---")
    expr_str = input("Digite a expressão (ex: x**2): ")
    var_str = input("Digite a variável (ex: x): ")
    
    print("Limites da integral (deixe em branco para integral indefinida):")
    lower_str = input("Limite inferior (ex: 0): ")
    upper_str = input("Limite superior (ex: 1): ")
    
    # Converte "" para None
    lower_limit = lower_str if lower_str else None
    upper_limit = upper_str if upper_str else None

    try:
        print("Cliente: Solicitando integral ao servidor...")
        result = proxy.calculate_integral(expr_str, var_str, lower_limit, upper_limit)
        print("\n*** Resultado do Servidor ***")
        if lower_limit:
            print(f"A integral de ({expr_str}) de {lower_limit} a {upper_limit} é:")
        else:
            print(f"A integral indefinida de ({expr_str}) é:")
        print(f"==> {result}")
        print("*****************************\n")
        
    except Exception as e:
        print(f"\nErro na chamada remota: {e}\n")

def main():
    # 1. Conecta ao servidor
    task_server = get_server_proxy()
    if not task_server:
        return

    print("\n--- Validando Cenário 1: Cliente único, múltiplas tarefas (escolhidas) ---")

    # 2. Loop interativo para o usuário escolher
    while True:
        print("Qual cálculo deseja realizar?")
        print("  1 - Derivada")
        print("  2 - Integral")
        print("  0 - Sair")
        choice = input("Sua escolha: ")
        
        if choice == '1':
            run_derivative_task(task_server)
        elif choice == '2':
            run_integral_task(task_server)
        elif choice == '0':
            print("Saindo...")
            break
        else:
            print("Escolha inválida, tente novamente.")

if __name__ == "__main__":
    main()