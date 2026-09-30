"""Sistema de Gestão da Merenda Escolar - menu principal (integra os 5 módulos)."""
from modulos import cadastro, estoque, cardapio, distribuicao, relatorios


def criar_todas_as_tabelas():
    # A ordem importa: cadastro primeiro (outros módulos dependem dele)
    for modulo in (cadastro, estoque, cardapio, distribuicao, relatorios):
        modulo.criar_tabelas()


def main():
    criar_todas_as_tabelas()
    while True:
        print("\n=== GESTÃO DA MERENDA ESCOLAR ===")
        print("1 - Cadastros e usuários")
        print("2 - Estoque e alimentos")
        print("3 - Cardápio e planejamento")
        print("4 - Distribuição e atendimento")
        print("5 - Relatórios e painel")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()
        if opcao == "1":
            cadastro.menu()
        elif opcao == "2":
            estoque.menu()
        elif opcao == "3":
            cardapio.menu()
        elif opcao == "4":
            distribuicao.menu()
        elif opcao == "5":
            relatorios.menu()
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
