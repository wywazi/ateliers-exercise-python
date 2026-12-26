#construire un répartiteur de factures
total_cumule = 0

nombres_amis = 4

aperitifs = 37.89
plats_principaux = 57.34
desserts = 39.39
a_boire = 64.11

total_cumule += aperitifs + plats_principaux + desserts + a_boire
print(f'Facture totale de maintenant: {total_cumule:.2f}')

pourboir = total_cumule * 0.25
print(f'Montant de pourboire: {pourboir:.2f}')

total_cumule += pourboir
print(f'Total avec pourboire: {total_cumule:.2f}')

facture_totale = total_cumule / nombres_amis
print(f'Factures par personne: {facture_totale:.2f}')

chacun_paie = round(facture_totale, 2)
print(f'Chaque personne paie : {chacun_paie:.2f}')