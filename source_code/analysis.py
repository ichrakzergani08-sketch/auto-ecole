import sqlite3
import pandas as pd

#  Connexion à la base de données sql
conn = sqlite3.connect('database.db')

# chargement des données dans un DataFrame pandas
candidats = pd.read_sql_query("SELECT * FROM CANDIDAT", conn)
inscriptions = pd.read_sql_query("SELECT * FROM INSCRIPTION", conn)
paiments = pd.read_sql_query("SELECT * FROM PAIEMENT", conn)
vehicules = pd.read_sql_query("SELECT * FROM VEHICULE", conn)
moniteurs = pd.read_sql_query("SELECT * FROM MONITEUR", conn)
cours = pd.read_sql_query("SELECT * FROM COURS", conn)
suivis = pd.read_sql_query("SELECT * FROM SUIVI", conn)

# analyse des condidats
print("Nombre de candidats :", len(candidats))