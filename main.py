def saisir_budget():
    while True:
        try:
            budget = float(input("Entrez votre budget mensuel (€) : "))
            if budget >= 0:
                return budget
            print("Le budget doit être positif.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")


def saisir_depenses():
    depenses = []
    while True:
        libelle = input("\nNom de la dépense (ou 'fin' pour terminer) : ").strip()
        if libelle.lower() == "fin":
            break
        try:
            montant = float(input("Montant (€) : "))
            if montant < 0:
                print("Le montant doit être positif.")
                continue
            depenses.append((libelle, montant))
        except ValueError:
            print("Montant invalide, réessayez.")
    return depenses


def afficher_bilan(budget, depenses):
    total_depenses = sum(montant for _, montant in depenses)
    solde = budget - total_depenses
    print("\n--- Bilan du mois ---")
    print(f"Budget initial : {budget:.2f} €")
    print(f"Total dépenses : {total_depenses:.2f} €")
    print(f"Solde restant   : {solde:.2f} €")


def main():
    budget = saisir_budget()
    depenses = saisir_depenses()
    afficher_bilan(budget, depenses)


if __name__ == "__main__":
    main()

