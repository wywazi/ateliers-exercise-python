# Créer un validateur de profil d'employé
email = 'yusufmarvin@code.com'
print(f'Email: {email}')

position = email.find('@')
print(f'Position de @: {position}')

surnom = email[:position]
print(f'Surnom: {surnom}')

hat = '@' in email
print(f'Symbole @ a: {hat}')

com = '.com' in email
print(f'a .com: {com}')

nom = '  MarVIN yUSUf  '
print(f"Nom Original: '{nom}'")

nom_clean = nom.strip().title()
print(f"Nom clean: '{nom_clean}'")

mail = '  MARVINWAZZI@COMPAGNY.COM  '
mail_clean = mail.strip().lower()
print(f"Mail Original: '{mail}'")
print(f"Mail clean: '{mail_clean}'")

nom_badge = nom_clean.upper()
print(f'Nom sur le badge: {nom_badge}')

job = 'sOFTWARE ENGINEER'
job_clean = job.capitalize()
print(f'Job: {job_clean}')

at_pos = mail_clean.find('@')
mail_user = mail_clean[:at_pos]

print(f'mail: {mail_clean}')
print(f'Utilisateur: {mail_user}')

nom_affiche = mail_user.replace('.', ' ').title()
print(f'Nom affiché: {nom_affiche}')

phone = '123-456-7890'
phone_clean = phone.replace('-', '')
print(f'Phone avec des tirets: {phone}')
print(f'Phone sans tirets: {phone_clean}')

full_adresse = 'Anyama grand séminaire l75'
parts_adresse = full_adresse.split(', ')
print(f'Adresses en part: {parts_adresse}')

rejoint = ' | '.join(parts_adresse)
print(f'Rejoint: {rejoint}')

employe_code = 'EMP-2024-SD'
starts_avec_emp = employe_code.startswith('EMP')
ends_avec_com = mail_clean.endswith('.com')

print(f'Code: {employe_code}')
print(f'Commence avec EMP: {starts_avec_emp}')
print(f'Mail clean: {mail_clean}')
print(f'Fins avec .com: {ends_avec_com}')

badge_en_grand = nom_badge.isupper()
print(f'Badge est en majuscule: {badge_en_grand}')

mail_en_mini = mail_clean.islower()
print(f'Mail est en miniscule: {mail_en_mini}')

nombre_point = mail_clean.count('.')
nombre_tiret = employe_code.count('-')

print(f'Points dans mail: {nombre_point}')
print(f'Tirets dans code: {nombre_tiret}')