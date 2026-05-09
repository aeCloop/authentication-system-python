import json
import os
from getpass import getpass

ARQUIVO = "users.json"


# Cria o arquivo JSON caso ele não exista
def inicializar_arquivo():
    if not os.path.exists(ARQUIVO):
        with open(ARQUIVO, "w") as arquivo:
            json.dump([], arquivo)


# Carrega usuários do arquivo
def carregar_usuarios():
    inicializar_arquivo()

    with open(ARQUIVO, "r") as arquivo:
        return json.load(arquivo)


# Salva usuários no arquivo
def salvar_usuarios(usuarios):
    with open(ARQUIVO, "w") as arquivo:
        json.dump(usuarios, arquivo, indent=4)


# Cadastro de novo usuário
def cadastrar_usuario():
    usuarios = carregar_usuarios()

    usuario = input("Digite um usuário: ")

    # Verifica se usuário já existe
    for u in usuarios:
        if u["usuario"] == usuario:
            print("Usuário já existe!")
            return

    senha = getpass("Digite uma senha: ")

    novo_usuario = {
        "usuario": usuario,
        "senha": senha
    }

    usuarios.append(novo_usuario)

    salvar_usuarios(usuarios)

    print("Usuário cadastrado com sucesso!")


# Sistema de login
def fazer_login():
    usuarios = carregar_usuarios()

    usuario = input("Usuário: ")
    senha = getpass("Senha: ")

    # Verifica usuário e senha
    for u in usuarios:
        if u["usuario"] == usuario and u["senha"] == senha:
            print(f"Bem-vindo, {usuario}!")
            return

    print("Usuário ou senha incorretos!")