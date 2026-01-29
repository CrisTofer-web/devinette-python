import random

nombre_secret = random.randint(1, 100)
tentatives = 0

print("🎯 Devine le nombre entre 1 et 100")

while True:
    choix = int(input("Ton nombre : "))
    tentatives += 1

    if choix < nombre_secret:
        print("📉 Trop petit !")
    elif choix > nombre_secret:
        print("📈 Trop grand !")
    else:
        print(f"🎉 Bravo ! Tu as trouvé en {tentatives} tentatives.")
        break
