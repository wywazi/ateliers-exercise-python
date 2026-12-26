# Créer un générateur de profil d'employé
nom = 'Yusuf'

prenom = 'Marvin'

tout_nom = nom + ' ' + prenom

adresse = 'L75 Anyama'

adresse += ', Appartement 2ème étage 4B'

age_employe = 23
info_employe = tout_nom + ' à ' + str(age_employe) + ' ans'
print(info_employe)

annee_experience = 3
experience_info = 'Experience: ' + str(annee_experience) + ' ans'
print(experience_info)

position = 'Software Engineer'
salaire = 75000
carte_employe = f'Employee: {tout_nom} | Age: {age_employe} | Position: {position} | Salaire: €{salaire}'
print(carte_employe)

employe_code = 'DEV-2026-JD-001'
departement = employe_code[0:3]
print(departement)

annee_code = employe_code[4:8]
print(annee_code)

initiales = employe_code[9:11]
print(initiales)

dernier_trois = employe_code[-3:]
print(dernier_trois)