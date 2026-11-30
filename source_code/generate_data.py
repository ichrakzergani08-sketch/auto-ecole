# Importation des bibliothèques nécessaires
import random
import mysql.connector
import numpy as np
import csv
import json
from pathlib import Path

# Importation de la fonction de connexion à la base de données
from connection import connecte_db

# Définition du dossier de stockage des données
DATA_DIR = Path(__file__).parent / "data"
SEED = 42
