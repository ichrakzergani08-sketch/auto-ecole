
import mysql.connector

def connecte_db():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="auto_ecole"
        )

        print("Connexion réussie !")
        return db

    except mysql.connector.Error as e:
        print("Erreur :", e)
        return None
