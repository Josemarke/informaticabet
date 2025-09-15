from sistema import conexao, cursor

class Usuario:
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha

    def cadastro(self):
        cursor.execute("SELECT * FROM usuario WHERE email = %s", (self.email,))
        if cursor.fetchone():
            print("Já existe um usuário com este e-mail.")
            return
        cursor.execute(
            "INSERT INTO usuario (nome, email, senha) VALUES (%s, %s, %s)",
            (self.nome, self.email, self.senha)
        )
        conexao.commit()
        print(f"{self.nome} cadastrado com sucesso!")


    def login(self, cursor):
        "SELECT nome FROM usuarios WHERE email = %s AND senha = %s",
        (self.email, self.senha)

        resultado = cursor.fetchone()
        if resultado:
            nome_real = resultado[0]
            print(f'Bem vindo(a), {nome_real}.')
            return True
        else:
            print("E-mail ou senha incorreta.")
            return False



while True:
    print('Menu')
    print('-' * 100)
    print('1 - Cadastrar')
    print('2 - Login')
    print('3 - Sair')

    resultado_menu = str(input("Informe o numero desejado: "))

    if resultado_menu == "1":
        nome = input("Informe seu nome: ")
        email = input("Informe seu email: ")
        senha = int(input("Ïnforme a senha: "))
        usuario = Usuario(nome, email, senha)
        usuario.cadastro()

    elif resultado_menu == "2":
        email = input("Informe o email: ")
        senha = input("Informe a senha: ")
        usuario = Usuario(None, email, senha)
        usuario.login()
    elif resultado_menu == "3":
        cursor.close()
        conexao.close()
        print("Encerrando sistema!")
        break
    else:
        print("Senha inválida, Tente novamente.")
