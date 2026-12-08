senha_correta ="154896"
usuario_correto = "markadm"
 
print(" painel de login ")

usuario = input("Digite seu usuario: ")
senha = input("Digite sua senha: ")

if usuario == usuario_correto and senha == senha_correta:
    print("Login bem-sucedido!")
    
else:
    print("Usuario ou senha incorretos. Tente novamente.")