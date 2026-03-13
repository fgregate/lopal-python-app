MODULES = [
    {
        "id": "m1",
        "title": "Acolhimento e Hello World",
        "description": "Seu primeiro contato com Python. Aprenda a escrever textos na tela e receber dados do usuário.",
        "theory": (
            "O Python conversa com o computador usando comandos muito claros.\n\n"
            "• print() faz com que algo seja mostrado na sua tela.\n"
            "• input() faz com que o programa espere você digitar algo e apertar Enter.\n"
            "• Usamos o sinal = para guardar uma informação dentro de uma 'variável' (como uma gaveta).\n\n"
            "Exemplo:\n"
            "nome = input('Qual é o seu nome? ')\n"
            "print('Acesso liberado para', nome)"
        ),
        "exercises": [
            {
                "type": "multiple_choice",
                "question": "Qual é a função do comando print()?",
                "options": [
                    "Parar o programa.",
                    "Guardar uma variável.",
                    "Mostrar uma mensagem na tela.",
                    "Baixar a internet."
                ],
                "answer": 2,
                "explanation": "O comando print() é a saída de dados padrão! Ele envia informações para serem vistas pelo usuário."
            },
            {
                "type": "multiple_choice",
                "question": "Quando usamos a função input(), o que o programa faz?",
                "options": [
                    "Encerra silenciosamente.",
                    "Interrompe a execução até o usuário digitar algo e apertar Enter.",
                    "Calcula um número aleatório e segue em frente."
                ],
                "answer": 1,
                "explanation": "Correto! O input() é uma função bloqueante: ela espera ativamente por uma interação sua no teclado."
            }
        ]
    },
    {
        "id": "m2",
        "title": "Tipos de Dados",
        "description": "Aprenda a diferença entre letras e números para o interpretador do Python.",
        "theory": (
            "O computador não adivinha a sua intenção! Você tem que ser específico:\n\n"
            "• String (str): É apenas texto. '5' e '10' são tratados como palavras, não dá pra fazer contas.\n"
            "• Integer (int): São números inteiros matemáticos.\n"
            "• Float (float): São números decimais (como dinheiro, 10.50).\n\n"
            "Dica de ouro: O comando input() SEMPRE retorna texto! Se quiser somar idades, precisa usar int().\n"
            "Exemplo:\n"
            "idade = int(input('Qual sua idade? '))"
        ),
        "exercises": [
            {
                "type": "multiple_choice",
                "question": "Se rodarmos: variavel = input('Digite sua idade: '), de qual tipo será o dado salvo?",
                "options": ["int", "float", "String (texto)", "Booleano"],
                "answer": 2,
                "explanation": "input() sempre devolve String. O Python anota tudo como texto puro até que você ordene converter."
            },
            {
                "type": "multiple_choice",
                "question": "Como convertemos um texto em um número inteiro no Python?",
                "options": ["toInt()", "integer()", "int()", "parseInteiro()"],
                "answer": 2,
                "explanation": "Usamos a conversão int(). Ex: int('15') devolve o número 15."
            }
        ]
    },
    {
        "id": "m3",
        "title": "Condicionais (If e Else)",
        "description": "Permita que seu programa tome decisões diferentes baseadas na situação.",
        "theory": (
            "Um algoritmo inteligente escolhe caminhos! O bloco 'if' (se) fará uma pergunta. Se a reposta for VERDADEIRA, ele executa um bloco.\n\n"
            "O 'else' (senão) é o Plano B, acionado quando o 'if' for FALSO.\n\n"
            "Exemplo:\n"
            "senha = input('Senha: ')\n"
            "if senha == '123':\n"
            "    print('Acesso Permitido')\n"
            "else:\n"
            "    print('Senha Incorreta')\n\n"
            "Atenção: A indentação (os espacinhos antes do print) é FUNDAMENTAL no Python!"
        ),
        "exercises": [
            {
                "type": "multiple_choice",
                "question": "Qual é a diferença entre '=' e '==' em Python?",
                "options": [
                    "Não existe diferença.",
                    "'=' atribui um valor para uma variável, '==' compara se duas coisas são iguais.",
                    "'=' compara, '==' salva valores no banco."
                ],
                "answer": 1,
                "explanation": "Perfeito. '=' empurra algo para uma gaveta. '==' tira a trena e afere se a medida bate."
            }
        ]
    }
]
