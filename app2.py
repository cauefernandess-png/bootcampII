import requests

def buscar_cep(cep):
    url = f"https://viacep.com.br/ws/{cep}/json/"
    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()

        if "erro" not in dados:
            print("\nEndereço encontrado:")
            print(f"Rua: {dados['logradouro']}")
            print(f"Bairro: {dados['bairro']}")
            print(f"Cidade: {dados['localidade']}")
            print(f"Estado: {dados['uf']}")
        else:
            print("CEP não encontrado.")
    else:
        print("Erro na requisição.")

cep = input("Digite o CEP: ")
buscar_cep(cep)