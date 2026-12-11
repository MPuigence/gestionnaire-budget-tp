def saisir_budget():
    return float(input("Entrez votre budget mensuel (€) : "))


def main():
    budget = saisir_budget()
    depenses = []
    print(f"Budget enregistré : {budget:.2f} €")
    print(f"Nombre de dépenses initiales : {len(depenses)}")


if __name__ == "__main__":
    main()
