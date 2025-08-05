import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("KEY")
URL = os.getenv("URL")
FAVORITOS= "filmes_favoritos.json"

def buscar_filme_por_titulo(titulo):
    params = {
        "apikey": API_KEY,
        "t": titulo.lower()
    }
    resposta = requests.get(URL, params=params)
    if resposta.status_code == 200:
        dados = resposta.json()
        if dados.get("Response") == "True":
            return dados
        else:
            print("\nFilme não encontrado!")
    else:
        print("\nErro na requisição.")
        return None
    
def exibir_detalhes(filme):
    print(f"\n{filme['Title']} - ({filme['Year']})")
    print(f"Gênero   : {filme['Genre']}" if filme.get('Genre') != "N/A"else "Gênero   : Não disponível\n")
    print(f"Diretor  : {filme['Director']}" if filme.get('Director') != "N/A" else "Diretor  : Não disponível\n")
    print(f"Sinopse  : {filme['Plot']}\n" if filme.get('Plot') != "N/A" else "Sinopse  : Não disponível\n")

def carregar_favoritos():
    if os.path.exists(FAVORITOS):
        with open(FAVORITOS, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def adicionar_favoritos(filme):
    favoritos = carregar_favoritos()
    if any(f["imdbID"] == filme["imdbID"] for f in favoritos):
        print("\nEsse filme já está nos favoritos.")
    else:
        favoritos.append({
            "Title": filme["Title"],
            "Year": filme["Year"],
            "imdbID": filme["imdbID"]
        })
        salvar_favoritos(favoritos)
        print("\nFilme adicionado aos favoritos!")
    
def salvar_favoritos(favoritos):
    with open(FAVORITOS, "w", encoding="utf-8") as f:
        json.dump(favoritos, f, indent=4, ensure_ascii=False)
            

def listar_favoritos():
    favoritos = carregar_favoritos()
    if not favoritos:
        print("\nNenhum filme adicionado aos favoritos.")
        return
    print("\nFavoritos:\n")
    for id, filme in enumerate(favoritos, 1):
        print(f"[{id}] | {filme['Title']} | ({filme['Year']})")
        
def validar_opcao(opcao):
    if opcao not in ['1', '2', '3']:
        return False
    return True

def remover_favorito(id):
    favoritos = carregar_favoritos()
    if 0 < id <= len(favoritos):
        nome_filme = favoritos[id - 1]['Title']
        del favoritos[id - 1]
        salvar_favoritos(favoritos)
        print(f"\nFilme '{nome_filme}' removido dos favoritos!")
    else:
        print("\nID inválido! Tente novamente.")
    return favoritos

