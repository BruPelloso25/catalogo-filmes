from models.app import buscar_filme_por_titulo, exibir_detalhes, carregar_favoritos, adicionar_favoritos, salvar_favoritos, listar_favoritos, validar_opcao, remover_favorito

def main():
    while True:
        print("\n[1] Buscar Filme")
        print("[2] Visualizar Favoritos")
        print("[3] Remover Favorito")
        print("[4] Sair")
        opcao = input("\n>>> Digite uma opção (1, 2 ou 3): ")
        validar_opcao(opcao)
        if opcao == '1':
            titulo = input("\nDigite o título do filme: ").strip()
            filme = buscar_filme_por_titulo(titulo)
            if filme:
                exibir_detalhes(filme)
                print("[1] Adicionar aos Favoritos")
                print("[2] Voltar")
                opcao2 = input("\n>>> Digite uma opção (1 ou 2): ")
                validar_opcao(opcao2)
                if opcao2 == '1':
                    adicionar_favoritos(filme)
                elif opcao2 == '2':
                    continue
        elif opcao == '2':
            listar_favoritos()
        elif opcao == '3':
            try:
                id = int(input("\nDigite o ID do filme a ser removido: "))
                remover_favorito(id)
            except ValueError:
                print("\nPor favor, digite um número válido!")
        elif opcao == '4':
            print("\nPrograma Encerrado!")
            break
        else:
            print("\nOpção inválida! Tente novamente.")
            
if __name__ == "__main__":
    main()
                