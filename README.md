Este projeto implementa um sistema de cálculo distribuído usando a biblioteca Pyro5. Clientes podem submeter tarefas de cálculo simbólico (Derivadas e Integrais) para um ou mais servidores (workers) processarem remotamente.
Integrantes: Arthur Fernandes - Gabriel Danieli - João Vitor


Para executar o projeto, você precisará:
Python 3.x - Um ambiente virtual (venv) - As bibliotecas Pyro5 e SymPy: (Bash) pip install Pyro5 sympy

Para que o cliente e o servidor funcionem em máquinas com IPs diferentes. 
1: Escolha a Máquina do Name Server: - Escolha uma máquina na sua rede para ser o  central. Descubra o IP de rede local dela
2: Inicie o Name Server (Na Máquina do NS) : No terminal desta máquina, inicie o Name Server explicitamente nesse IP, EXEMPLO: pyro5-ns --host 192.168.1.50 (USE O IP DA SUA MAQUINA)
3: Inicie o Servidor (Na Máquina do Worker): Na máquina que irá rodar o server.py, você precisa "avisar" a ela onde o Name Server está. Fazemos isso definindo uma Variável de Ambiente antes de executar o script.
NO TERMINAL: 
# Diga ao Pyro onde está o NS
$env:PYRO_NS_HOST = '192.168.1.50'
# Rode o servidor
python server.py
4: Inicie o Cliente (Na Máquina do Cliente): Da mesma forma, na máquina que irá rodar o client.py, você precisa definir a exatamente mesma Variável de Ambiente.
NO TERMINAL:
# Diga ao Pyro onde está o NS
$env:PYRO_NS_HOST = '192.168.1.50'
# Rode o cliente
python client.py

 Sintaxe das Expressões (Nomenclatura): Ao usar o cliente (client.py), você digitará expressões matemáticas como strings. O servidor usa a biblioteca sympy para processá-las. 
  nomenclatura correta:
  Variáveis: Use letras como x, y, z.
  Potência (Expoente):
  Preferencial: Use ** (padrão do Python/SymPy). Ex: x**2 para $x^2$.
  Atalho: O servidor também traduz ^ para **. Ex: x^2 (será convertido para x**2).
  Multiplicação: Use *. Ex: 2*x ou x * 5.
  Divisão: Use /. Ex: x / 2.
  Raiz Quadrada:sqrt(x)ou x**(1/2) (potência fracionária)ou x^(1/2) (usando o atalho)
  Outras Raízes:Raiz Cúbica: cbrt(x) ou x**(1/3)Raiz N-ésima: root(x, n) (ex: root(x, 5) para $\sqrt[5]{x}$) ou x**(1/n)
  Funções Trigonométricas: sin(x), cos(x), tan(x), etc.
  Constantes:pi para o número Pi ($\pi$). e para o número de Euler ($e$).
  Parênteses: Use () para agrupar termos. Ex: (x + 2) * 5.
  Exemplos de Expressões Válidas:x^2 + 2*x + 1sin(x*pi) / 2sqrt(x^2 + y^2)(x+1) / (x-1)e**(2*x)
