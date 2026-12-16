# ==========================================
# RESEAU DE NEURONES AUTO-ENTRAINABLE
# Architecture : 2 -> 2 -> 1
# Aucune bibliothèque externe
# ==========================================

# 1. FONCTION D'ACTIVATION
# ==========================================

def relu(x):
    return max(0, x)


# Dérivée de ReLU
def relu_derivative(x):
    return 1 if x > 0 else 0


# 2. DONNEES D'ENTRAINEMENT
# ==========================================

# Distance, pluie, prix réel

donnees = [
    (1, 0, 3),
    (4, 0, 9)
]

# Ajouter ici les véritables tarifs avec pluie
# Exemple de format :
# (distance, 1, prix_reel)


# 3. INITIALISATION DES PARAMETRES
# ==========================================

# Neurone caché h1
w11 = 2.0
w12 = 1.0
b1 = -3.0

# Neurone caché h2
w21 = 1.0
w22 = 4.0
b2 = -2.0

# Neurone de sortie
v1 = 0.5
v2 = 0.5
b3 = 1.0


# 4. HYPERPARAMETRES
# ==========================================

learning_rate = 0.01
epochs = 2000


# 5. FONCTION DE PREDICTION
# ==========================================

def predire(distance, pluie):

    h1 = relu(w11 * distance + w12 * pluie + b1)

    h2 = relu(w21 * distance + w22 * pluie + b2)

    prix = v1 * h1 + v2 * h2 + b3

    return prix


# 6. AVANT ENTRAINEMENT
# ==========================================

print("=== AVANT ENTRAINEMENT ===")

for distance, pluie, prix_reel in donnees:

    prediction = predire(distance, pluie)

    print(
        f"Distance : {distance} km | "
        f"Réel : {prix_reel:.2f} € | "
        f"Prédit : {prediction:.2f} €"
    )


# 7. ENTRAINEMENT DU RESEAU
# ==========================================

for epoch in range(epochs):

    perte_totale = 0

    for distance, pluie, prix_reel in donnees:

        # ----------------------------------
        # A. FORWARD PROPAGATION
        # ----------------------------------

        z1 = w11 * distance + w12 * pluie + b1
        z2 = w21 * distance + w22 * pluie + b2

        h1 = relu(z1)
        h2 = relu(z2)

        prediction = v1 * h1 + v2 * h2 + b3


        # ----------------------------------
        # B. CALCUL DE L'ERREUR
        # ----------------------------------

        erreur = prediction - prix_reel

        perte = erreur ** 2

        perte_totale += perte


        # ----------------------------------
        # C. BACKPROPAGATION
        # ----------------------------------

        # Gradient de la fonction de perte
        d_prediction = 2 * erreur

        # Gradients du neurone de sortie
        d_v1 = d_prediction * h1
        d_v2 = d_prediction * h2
        d_b3 = d_prediction

        # Propagation de l'erreur vers h1
        d_z1 = (
            d_prediction
            * v1
            * relu_derivative(z1)
        )

        # Propagation de l'erreur vers h2
        d_z2 = (
            d_prediction
            * v2
            * relu_derivative(z2)
        )

        # Gradients du neurone h1
        d_w11 = d_z1 * distance
        d_w12 = d_z1 * pluie
        d_b1 = d_z1

        # Gradients du neurone h2
        d_w21 = d_z2 * distance
        d_w22 = d_z2 * pluie
        d_b2 = d_z2


        # ----------------------------------
        # D. DESCENTE DE GRADIENT
        # ----------------------------------

        # Correction du neurone de sortie
        v1 -= learning_rate * d_v1
        v2 -= learning_rate * d_v2
        b3 -= learning_rate * d_b3

        # Correction du neurone h1
        w11 -= learning_rate * d_w11
        w12 -= learning_rate * d_w12
        b1 -= learning_rate * d_b1

        # Correction du neurone h2
        w21 -= learning_rate * d_w21
        w22 -= learning_rate * d_w22
        b2 -= learning_rate * d_b2


    # Erreur quadratique moyenne (MSE)

    mse = perte_totale / len(donnees)

    if epoch % 100 == 0:
        print(
            f"Epoch {epoch:4d} | "
            f"Erreur moyenne : {mse:.8f}"
        )


# 8. AFFICHAGE DES PARAMETRES APPRIS
# ==========================================

print("\n=== PARAMETRES APPRIS ===")

print("\nNeurone h1")
print("w11 =", w11)
print("w12 =", w12)
print("b1  =", b1)

print("\nNeurone h2")
print("w21 =", w21)
print("w22 =", w22)
print("b2  =", b2)

print("\nNeurone de sortie")
print("v1  =", v1)
print("v2  =", v2)
print("b3  =", b3)


# 9. VERIFICATION APRES ENTRAINEMENT
# ==========================================

print("\n=== APRES ENTRAINEMENT ===")

for distance, pluie, prix_reel in donnees:

    prediction = predire(distance, pluie)

    print(
        f"Distance : {distance} km | "
        f"Réel : {prix_reel:.2f} € | "
        f"Prédit : {prediction:.2f} €"
    )


# 10. UTILISATION DU RESEAU (INFERENCE)
# ==========================================

print("\n=== UTILISATION DU RESEAU ===")

while True:

    saisie = input("\nDistance en km (q pour quitter) : ")

    if saisie.lower() == "q":
        break

    try:
        distance = float(saisie.replace(",", "."))

        pluie = int(input("Pluie (0 = non, 1 = oui) : "))

        if distance < 0 or pluie not in (0, 1):
            print("Valeurs invalides.")
            continue

        if pluie == 1 and not any(
            p == 1 for _, p, _ in donnees
        ):
            print(
                "Attention : le réseau n'a pas appris "
                "les tarifs avec pluie."
            )

        prix = predire(distance, pluie)

        print(f"Prix prédit : {prix:.2f} €")

    except ValueError:
        print("Saisie invalide.")
