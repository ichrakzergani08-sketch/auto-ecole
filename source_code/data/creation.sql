CREATE DATABASE IF NOT EXISTS auto_ecole;
USE auto_ecole;

CREATE TABLE CANDIDAT (
    id_candidat INT PRIMARY KEY AUTO_INCREMENT,
    nom VARCHAR(50),
    prenom VARCHAR(50),
    date_nai DATE,
    telephone VARCHAR(20)
);

CREATE TABLE INSCRIPTION (
    id_inscription INT PRIMARY KEY AUTO_INCREMENT,
    date_inscription DATE,
    type_permis VARCHAR(20),
    prix_formatio DECIMAL(10, 2),
    id_candidat INT,
    FOREIGN KEY (id_candidat) REFERENCES CANDIDAT(id_candidat)
);

CREATE TABLE PAIMENT (
    id_paiment INT PRIMARY KEY AUTO_INCREMENT,
    montant DECIMAL(10, 2),
    date_paiment DATE,
    mode_paiement VARCHAR(30),
    id_inscription INT,
    FOREIGN KEY (id_inscription) REFERENCES INSCRIPTION(id_inscription)
);

CREATE TABLE VEHICULE (
    id_vehicule INT PRIMARY KEY AUTO_INCREMENT,
    matricule VARCHAR(30),
    type_vehicule VARCHAR(30),
    marque VARCHAR(50)
);

CREATE TABLE MONUTEUR (
    id_monuteur INT PRIMARY KEY AUTO_INCREMENT,
    nom VARCHAR(50),
    prenom VARCHAR(50),
    telephone VARCHAR(20),
    speciality VARCHAR(50),
    id_vehicule INT,
    FOREIGN KEY (id_vehicule) REFERENCES VEHICULE(id_vehicule)
);

CREATE TABLE COURS (
    id_cours INT PRIMARY KEY AUTO_INCREMENT,
    type_course VARCHAR(50),
    date_cours DATE,
    duree_heure INT,
    id_moniteur INT,
    FOREIGN KEY (id_moniteur) REFERENCES MONUTEUR(id_monuteur)
);

CREATE TABLE SUIVI (
    id_candidat INT,
    id_cours INT,
    PRIMARY KEY (id_candidat, id_cours),
    FOREIGN KEY (id_candidat) REFERENCES CANDIDAT(id_candidat),
    FOREIGN KEY (id_cours) REFERENCES COURS(id_cours)
);
