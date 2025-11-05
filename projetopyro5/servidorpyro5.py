import Pyro5.api
import Pyro5.errors
import sympy as sp
import time

@Pyro5.api.expose
class CalculusServer(object):
    
    def calculate_derivative(self, expression_str, variable_str):
        """
        Calcula a derivada de uma expressão em relação a uma variável.
        Ambos são recebidos como strings.
        """
        print(f"Recebido pedido [Derivada]: d({expression_str}) / d({variable_str})")
        
        try:
            # Converte as strings em símbolos e expressões do SymPy
            var = sp.symbols(variable_str)
            expr = sp.sympify(expression_str)
            
            start_time = time.time()
            
            # O cálculo simbólico
            derivative = sp.diff(expr, var)
            
            end_time = time.time()
            
            result_str = str(derivative)
            print(f"Cálculo concluído em {end_time - start_time:.6f}s. Resultado: {result_str}")
            
            # Retorna o resultado como string
            return result_str
            
        except Exception as e:
            print(f"Erro ao processar derivada: {e}")
            # Propaga o erro de volta para o cliente
            raise ValueError(f"Erro no servidor ao processar derivada: {e}")

    def calculate_integral(self, expression_str, variable_str, lower_limit_str=None, upper_limit_str=None):
        """
        Calcula a integral (definida ou indefinida) de uma expressão.
        Tudo é recebido como string.
        """
        print(f"Recebido pedido [Integral]: integrate({expression_str})")

        try:
            var = sp.symbols(variable_str)
            expr = sp.sympify(expression_str)
            
            start_time = time.time()
            
            if lower_limit_str is not None and upper_limit_str is not None:
                # Integral Definida
                print(f"  -> Limites: de {lower_limit_str} a {upper_limit_str}")
                a = sp.sympify(lower_limit_str)
                b = sp.sympify(upper_limit_str)
                integral = sp.integrate(expr, (var, a, b))
            else:
                # Integral Indefinida
                print("  -> Integral indefinida")
                integral = sp.integrate(expr, var)
            
            end_time = time.time()
            
            result_str = str(integral)
            print(f"Cálculo concluído em {end_time - start_time:.6f}s. Resultado: {result_str}")
            
            return result_str

        except Exception as e:
            print(f"Erro ao processar integral: {e}")
            raise ValueError(f"Erro no servidor ao processar integral: {e}")


def main():
    # Escuta em todos os IPs (0.0.0.0) para ser acessível na rede
    daemon = Pyro5.api.Daemon(host="172.31.13.9")
    
    try:
        ns = Pyro5.api.locate_ns()
    except Pyro5.errors.NamingError:
        print("Erro: Não foi possível localizar o Name Server.")
        print("Execute 'pyro5-ns --host <SEU_IP>' em um terminal.")
        return

    # Registra a classe
    uri = daemon.register(CalculusServer)
    
    # Registra no Name Server com um nome lógico
    ns.register("example.calculus.worker", uri)

    print("Servidor (Worker) de Cálculo está pronto.")
    print(f"Registrado como: example.calculus.worker")
    print(f"URI do objeto: {uri}")
    
    daemon.requestLoop()

if __name__ == "__main__":
    main()