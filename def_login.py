def login():
    username = input("Digite seu nome de usuário: ")
    password = input("Digite sua senha: ")
    if username == "admin" and password == "1234":
        print("Login bem-sucedido! Bem-vindo, admin!")
    else:
        print("Login falhou! Nome de usuário ou senha incorretos.")
login()
