import os
import sqlite3
import generate_data

DB_PATH = "data/auto_ecole.db"
SCHEMA_PATH = "data/creation.sql"
#see if db are ther or not if  conditon in main generating in generat
db_is_there = False
db_isfull = False
quiry_bds_func = False
math_based = False



# Function 1: Only checks if the .db file exists on disk
def check_db_exists(db_path):
    db_is_there = os.path.exists(db_path)
    return db_is_there


# Function 2: Takes 'db_is_there' boolean; if True, checks if DB has data
def check_db_isfull(db_path, db_is_there):
    if not db_is_there:
        return False

    conn = sqlite3.connect(db_path)
    try:
        count = conn.execute("SELECT COUNT(*) FROM CANDIDAT").fetchone()
        db_isfull = count > 0
    except sqlite3.OperationalError:
        # File exists, but tables haven't been created yet
        db_isfull = False
    finally:
        conn.close()

    return db_isfull

#calling function form generator passing db_is_there  and db_isfull
 
 def qu():
    choi = input("1==>edit\n2==>spectate\n3==>exit")
    if choi == "1":
        print("edit")
    elif choi == "2":
        editssh=input("profit this month ,credit ,show specific student ;name prenom ...")
        if editssh == 1:
            print("profit this month")
        elif editssh == 2:
            print("credit")
        elif editssh == 3:
            print("show specific student ;name prenom ...")
        
    else :
        breakpoint       

 #2 print menus wiht funciton =funciton split itno tow basic squirs and math based func
\ n
 #db quirys clone data from db use it on class objects  then if confirmed apply em to db

 #math based func pull info from db clon em into class models pass vlaue to func that live in
 #analyst analys return valus if funct need charts main  stor valus form anlyst into var and 
 #call anlysis to creat chart then it show 
 #and meny have tow tabs edit (first part)and (read only)analysis
 # 



 