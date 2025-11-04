import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import joblib

# Chargement du modèle et de l'encodeur
model = joblib.load("meilleur_modele_random_forest.pkl")
label_encoder = joblib.load("encoder_categorie.pkl")

# Dictionnaires d'encodage
situation_map = {
    'Célibataire': 0,
    'Marié': 1,
    'En Couple': 1,  # "En Couple" est encodé comme "Marié"
    'Divorcé': 2,
    'Séparé': 3
}
voiture_map = {'FAUX': 0, 'VRAI': 1}

# Fonction de prédiction
def predire():
    try:
        age = int(entry_age.get())
        taux = float(entry_taux.get())
        enfants = int(entry_enfants.get())
        situation = situation_map[combo_situation.get()]
        voiture = voiture_map[combo_voiture.get()]
        sexe = combo_sexe.get()  # Récupéré mais non utilisé dans la prédiction

        X = pd.DataFrame([{
            'Taux': taux,
            'NbEnfants': enfants,
            'SituationFamiliale': situation,
            'DeuxiemeVoiture': voiture
        }])

        prediction = model.predict(X)[0]
        categorie = label_encoder.inverse_transform([prediction])[0]
        messagebox.showinfo("Résultat", f"Catégorie prédite : {categorie}")
    except Exception as e:
        messagebox.showerror("Erreur", str(e))

# Interface graphique
fenetre = tk.Tk()
fenetre.title("Prédiction de catégorie de véhicule")
fenetre.geometry("300x420")

# Champs de saisie utilisateur
tk.Label(fenetre, text="Âge").pack()
entry_age = tk.Entry(fenetre)
entry_age.pack()

tk.Label(fenetre, text="Taux").pack()
entry_taux = tk.Entry(fenetre)
entry_taux.pack()

tk.Label(fenetre, text="Nombre d'enfants").pack()
entry_enfants = tk.Entry(fenetre)
entry_enfants.pack()

tk.Label(fenetre, text="Sexe").pack()
combo_sexe = ttk.Combobox(fenetre, values=["F", "M"])
combo_sexe.current(0)
combo_sexe.pack()

tk.Label(fenetre, text="Situation familiale").pack()
combo_situation = ttk.Combobox(
    fenetre,
    values=["Célibataire", "Marié", "En Couple", "Divorcé", "Séparé"]
)
combo_situation.current(0)
combo_situation.pack()

tk.Label(fenetre, text="Deuxième voiture").pack()
combo_voiture = ttk.Combobox(fenetre, values=["FAUX", "VRAI"])
combo_voiture.current(0)
combo_voiture.pack()

# Bouton de prédiction
tk.Button(fenetre, text="Prédire", command=predire, bg="lightblue").pack(pady=20)

fenetre.mainloop()
