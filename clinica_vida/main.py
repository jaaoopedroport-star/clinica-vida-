"""Sistema de Gestão de Pacientes – Clínica Vida+."""


def ler_texto(mensagem):
    """Lê um texto obrigatório, sem aceitar campos vazios."""
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Entrada inválida. O campo não pode ficar vazio.")


def ler_idade():
    """Lê uma idade inteira não negativa."""
    while True:
        entrada = input("Idade: ").strip()
        try:
            idade = int(entrada)
            if idade < 0:
                print("Entrada inválida. A idade não pode ser negativa.")
                continue
            return idade
        except ValueError:
            print("Entrada inválida. Digite a idade em números inteiros.")


def cadastrar_paciente(pacientes):
    """Solicita os dados e adiciona um paciente à lista."""
    print("\n--- Cadastro de paciente ---")
    paciente = {
        "nome": ler_texto("Nome: "),
        "idade": ler_idade(),
        "telefone": ler_texto("Telefone: "),
    }
    pacientes.append(paciente)
    print(f"Paciente {paciente['nome']} cadastrado com sucesso!")


def exibir_estatisticas(pacientes):
    """Exibe quantidade, idade média e extremos de idade."""
    print("\n--- Estatísticas ---")
    total = len(pacientes)
    print(f"Total de pacientes: {total}")
    if total == 0:
        print("Cadastre pacientes para consultar a idade média e as idades extremas.")
        return
    media = sum(paciente["idade"] for paciente in pacientes) / total
    mais_novo = min(pacientes, key=lambda paciente: paciente["idade"])
    mais_velho = max(pacientes, key=lambda paciente: paciente["idade"])
    print(f"Idade média: {media:.1f} anos")
    print(f"Paciente mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)")


def exibir_paciente(paciente, numero=None):
    """Mostra os dados de um paciente de forma organizada."""
    prefixo = f"{numero}. " if numero is not None else ""
    print(f"{prefixo}{paciente['nome']} | {paciente['idade']} anos | Telefone: {paciente['telefone']}")


def buscar_paciente(pacientes):
    """Busca pacientes cujo nome contenha o texto informado."""
    if not pacientes:
        print("\nAinda não há pacientes cadastrados.")
        return
    termo = ler_texto("\nDigite o nome (ou parte dele) para buscar: ").casefold()
    encontrados = [paciente for paciente in pacientes if termo in paciente["nome"].casefold()]
    if not encontrados:
        print("Nenhum paciente encontrado com esse nome.")
        return
    print(f"\n--- Resultado da busca ({len(encontrados)}) ---")
    for numero, paciente in enumerate(encontrados, start=1):
        exibir_paciente(paciente, numero)


def listar_pacientes(pacientes):
    """Lista todos os pacientes cadastrados."""
    print("\n--- Pacientes cadastrados ---")
    if not pacientes:
        print("Ainda não há pacientes cadastrados.")
        return
    for numero, paciente in enumerate(pacientes, start=1):
        exibir_paciente(paciente, numero)


def exibir_menu():
    """Exibe o menu principal."""
    print("\n=== SISTEMA CLÍNICA VIDA+ ===")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar todos os pacientes")
    print("5. Sair")


def executar_sistema():
    """Executa o menu em loop até o usuário escolher sair."""
    pacientes = []
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            cadastrar_paciente(pacientes)
        elif opcao == "2":
            exibir_estatisticas(pacientes)
        elif opcao == "3":
            buscar_paciente(pacientes)
        elif opcao == "4":
            listar_pacientes(pacientes)
        elif opcao == "5":
            print("Sistema encerrado. Até logo!")
            break
        else:
            print("Opção inválida. Escolha um número de 1 a 5.")


if __name__ == "__main__":
    try:
        executar_sistema()
    except (EOFError, KeyboardInterrupt):
        print("\nExecução encerrada.")
