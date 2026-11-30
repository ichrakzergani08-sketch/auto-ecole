-- Enable foreign keys in SQLite (must also be run on every Python connection)
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS CANDIDAT (
    id_candidat INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prenom TEXT NOT NULL,
    date_nai TEXT NOT NULL,                                      -- Format: YYYY-MM-DD
    telephone TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS INSCRIPTION (
    id_inscription INTEGER PRIMARY KEY AUTOINCREMENT,
    date_inscription TEXT NOT NULL DEFAULT (date('now')),        -- Format: YYYY-MM-DD
    type_permis TEXT NOT NULL CHECK (type_permis IN ('A', 'A1', 'B', 'C', 'D', 'EB', 'EC', 'ED')),
    prix_formatio REAL NOT NULL CHECK (prix_formatio >= 0),
    id_candidat INTEGER NOT NULL,
    FOREIGN KEY (id_candidat) REFERENCES CANDIDAT(id_candidat) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS PAIMENT (
    id_paiment INTEGER PRIMARY KEY AUTOINCREMENT,
    montant REAL NOT NULL CHECK (montant > 0),
    date_paiment TEXT NOT NULL DEFAULT (date('now')),            -- Format: YYYY-MM-DD
    mode_paiement TEXT NOT NULL CHECK (mode_paiement IN ('ESPECE', 'CHEQUE', 'VIREMENT', 'CARTE')),
    id_inscription INTEGER NOT NULL,
    FOREIGN KEY (id_inscription) REFERENCES INSCRIPTION(id_inscription) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS VEHICULE (
    id_vehicule INTEGER PRIMARY KEY AUTOINCREMENT,
    matricule TEXT NOT NULL UNIQUE,
    type_vehicule TEXT NOT NULL CHECK (type_vehicule IN ('MOTO', 'VOITURE', 'CAMION', 'BUS', 'REMORQUE')),
    marque TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS MONUTEUR (
    id_monuteur INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prenom TEXT NOT NULL,
    telephone TEXT NOT NULL UNIQUE,
    speciality TEXT NOT NULL CHECK (speciality IN ('A', 'A1', 'B', 'C', 'D', 'EB', 'EC', 'ED')),
    id_vehicule INTEGER,
    FOREIGN KEY (id_vehicule) REFERENCES VEHICULE(id_vehicule) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS COURS (
    id_cours INTEGER PRIMARY KEY AUTOINCREMENT,
    type_course TEXT NOT NULL CHECK (type_course IN ('CODE', 'CONDUITE', 'PARC')),
    date_cours TEXT NOT NULL,                                    -- Format: YYYY-MM-DD HH:MM
    duree_heure INTEGER NOT NULL CHECK (duree_heure > 0),
    id_moniteur INTEGER NOT NULL,
    FOREIGN KEY (id_moniteur) REFERENCES MONUTEUR(id_monuteur) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS SUIVI (
    id_candidat INTEGER NOT NULL,
    id_cours INTEGER NOT NULL,
    PRIMARY KEY (id_candidat, id_cours),
    FOREIGN KEY (id_candidat) REFERENCES CANDIDAT(id_candidat) ON DELETE CASCADE,
    FOREIGN KEY (id_cours) REFERENCES COURS(id_cours) ON DELETE CASCADE
);
