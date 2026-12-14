# Ex 17 - Analisador de respostas em dicionario.

#integrantes:
#Bráulio Gonçalves António
#Júlia Sebastião
#Victória Binga

resposta = {"status": "ok", "dados": {"perfil": "admin", "ativo": True}}
# opções para testes:
# resposta = {"status": "ok", "dados": {"perfil": "user", "ativo": True}}
# resposta = {"status": "ok", "dados": {"perfil": "user", "ativo": False}}
# resposta = {"status": "erro", "codigo": 401}
# resposta = {"status": "erro", "codigo": 403}
# resposta = {"status": "erro", "codigo": 404}
# resposta = {"status": "ok"}


match resposta:
    case {"status": "ok", "dados": {"perfil": "admin", "ativo": True}}:
        print("Utilizador ADMIN ativo.")
        print("Permissões: ler, escrever, apagar, gerir utilizadores.")

    case {"status": "ok", "dados": {"perfil": "user", "ativo": True}}:
        print("Utilizador normal ativo.")
        print("Permissões: ler e escrever.")

    case {"status": "ok", "dados": {"perfil": perfil, "ativo": False}}:
        print(f"Conta {perfil} inativa. Acesso bloqueado.")

    case {"status": "erro", "codigo": 401}:
        print("Erro 401: Não autorizado. Faça login novamente.")

    case {"status": "erro", "codigo": 403}:
        print("Erro 403: Proibido. Sem permissão para este recurso.")

    case {"status": "erro", "codigo": 404}:
        print("Erro 404: Recurso não encontrado.")

    case {"status": "erro", "codigo": codigo}:
        print(f"Erro {codigo}: Falha na API.")

    case _:
        print("Resposta Json malformada: formato inesperado.")