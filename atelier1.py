# Programme Python pour afficher une galerie de photos dans le terminal
print('-' * 34)
print('\nBienvenue dans ma galerie de photos Python\n')
print('-' * 34 + '\n')

visage_homme = '(^_^)'
bras_homme = '>-|-<'
jambe_homme = '_/ \_'

cadre = '||'

haut_chat = '(\'.\')__/'
bas_chat = '    //\\\\'

espace = ' '
personne_spacer = espace * 8
famille_spacer = espace * 4
chat_spacer = espace * 10

# People photo
print(personne_spacer + cadre + '=============' + cadre)
print(personne_spacer + cadre, visage_homme, visage_homme, cadre)
print(personne_spacer + cadre, bras_homme, bras_homme, cadre)
print(personne_spacer + cadre, jambe_homme, jambe_homme, cadre)
print(personne_spacer + cadre + '=============' + cadre + '\n')

# Family photo
print(famille_spacer + cadre + '=' * 22 + cadre)
print(famille_spacer + cadre + espace * 22 + cadre)
print(famille_spacer + cadre, visage_homme + espace * 10 + visage_homme, cadre)
print(famille_spacer + cadre, bras_homme, haut_chat, bras_homme, cadre)
print(famille_spacer + cadre, jambe_homme, bas_chat, jambe_homme, cadre)
print(famille_spacer + cadre + espace * 22 + cadre)
print(famille_spacer + cadre + '=' * 22 + cadre + '\n')

# Cat photo
print(chat_spacer + cadre + '==========' + cadre)
print(chat_spacer + cadre, haut_chat, cadre)
print(chat_spacer + cadre, bas_chat, cadre)
print(chat_spacer + cadre + '==========' + cadre)