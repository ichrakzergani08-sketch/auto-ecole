import sqlite3

"""her willl start by proritys"""
class CANDIDAT:
    def __init__(self, id_candidat, nom, prenom, date_nai, telephone):
        self.id_candidat = id_candidat
        self.nom = nom
        self.prenom = prenom
        self.date_nai = date_nai
        self.telephone = telephone
#note that  db_path is path of database and value of it have been clarified in main.py lign 5
    def insert(self, db_path):
        with sqlite3.connect(db_path) as db:
            db.execute("PRAGMA foreign_keys = ON;")
            cursor = db.execute(
                "INSERT INTO CANDIDAT (nom, prenom, date_nai, telephone) VALUES (?, ?, ?, ?)",
                (self.nom, self.prenom, self.date_nai, self.telephone)
            )
            self.id_candidat = cursor.lastrowid
            # grab id from db
            #(will id is auto increamt so you normaly pass autoincrement)

class INSCRIPTION:
    def __init__(self, id_inscription, date_inscription, type_permis, prix_formatio, id_candidat):
        self.id_inscription = id_inscription
        self.date_inscription = date_inscription
        self.type_permis = type_permis
        self.prix_formatio = prix_formatio
        self.id_candidat = id_candidat


class PAIMENT:
    def __init__(self, id_paiment, montant, date_paiment, mode_paiement, id_inscription):
        self.id_paiment = id_paiment
        self.montant = montant
        self.date_paiment = date_paiment
        self.mode_paiement = mode_paiement
        self.id_inscription = id_inscription


class VEHICULE:
    def __init__(self, id_vehicule, matricule, type_vehicule, marque):
        self.id_vehicule = id_vehicule
        self.matricule = matricule
        self.type_vehicule = type_vehicule
        self.marque = marque


class MONUTEUR:
    def __init__(self, id_monuteur, nom, prenom, telephone, speciality, id_vehicule):
        self.id_monuteur = id_monuteur
        self.nom = nom
        self.prenom = prenom
        self.telephone = telephone
        self.speciality = speciality
        self.id_vehicule = id_vehicule


class COURS:
    def __init__(self, id_cours, type_course, date_cours, duree_heure, id_moniteur):
        self.id_cours = id_cours
        self.type_course = type_course
        self.date_cours = date_cours
        self.duree_heure = duree_heure
        self.id_moniteur = id_moniteur


class SUIVI:
    def __init__(self, id_candidat, id_cours):
        self.id_candidat = id_candidat
        self.id_cours = id_cours

"""totale count of 7 tables """
#golden rule clone operat confirme apply
"""here methods will be"""



import sqlite3

class BaseModel:
    table_name = ""
    pk_name = ""

    def insert(self, db_path):
        # Grab all properties except the primary key (so SQLite AUTOINCREMENT handles it)
        fields = {k: v for k, v in vars(self).items() if k != self.pk_name}
        cols = ", ".join(fields.keys())
        placeholders = ", ".join(["?"] * len(fields))

        sql = f"INSERT INTO {self.table_name} ({cols}) VALUES ({placeholders})"
        with sqlite3.connect(db_path) as db:
            db.execute("PRAGMA foreign_keys = ON;")
            cursor = db.execute(sql, tuple(fields.values()))
            setattr(self, self.pk_name, cursor.lastrowid)

    def update(self, db_path):
        fields = {k: v for k, v in vars(self).items() if k != self.pk_name}
        set_clause = ", ".join([f"{k} = ?" for k in fields.keys()])
        pk_value = getattr(self, self.pk_name)

        sql = f"UPDATE {self.table_name} SET {set_clause} WHERE {self.pk_name} = ?"
        with sqlite3.connect(db_path) as db:
            db.execute("PRAGMA foreign_keys = ON;")
            db.execute(sql, tuple(fields.values()) + (pk_value,))

    def delete(self, db_path):
        pk_value = getattr(self, self.pk_name)
        sql = f"DELETE FROM {self.table_name} WHERE {self.pk_name} = ?"
        with sqlite3.connect(db_path) as db:
            db.execute("PRAGMA foreign_keys = ON;")
            db.execute(sql, (pk_value,))
