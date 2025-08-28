#GuessTheNumber

import random
import time


print ()
print ()
print ("==============================================")
print ("        G U E S S - T H E - N U M B E R       ")
print ("==============================================")
print ()
print ()



def spiel_starten_leicht (): 
    geheimzahl= random.randint (0, 10)
    versuch= 0
    time.sleep (0.5)
    print ()
    print ()
    print(f"Eine zufällige Zahl wurde generiert.")
    time.sleep (0.5)
    print ()
    print ()
    print ()
    print ()


    while True:
        eingabe = int(input(f"Gib deine Zahl zwischen 0-10 an: "))

        if eingabe == ValueError:
            print (f"Bitte gib eine Zahl ein!")
            print (f"Programm wird beendet.")
            time.sleep (0.5)
            break


        if geheimzahl > eingabe:
            time.sleep (0.2)
            print (f"Deine Zahl ist zu klein.")
            versuch += 1
        elif geheimzahl < eingabe:
            time.sleep (0.2)
            print (f"Deine Zahl ist zu groß.")
            versuch += 1
        else:
            time.sleep (0.2)
            print (f"Deine Zahl ist richtig!")
            time.sleep (0.5)
            print()
            print()
            break


        print (f"Versuch Nummer: {versuch}")
        print ()
        print ()


        if versuch == 3:
            print ()
            print ()
            print ("Zu viele Versuche!")
            print (f"Die richtige Zahl wäre {geheimzahl}")
            print ("Game Over.")
            print ()
            print ()
            break
def spiel_starten_mittel (): 
    geheimzahl= random.randint (0, 50)
    versuch= 0
    time.sleep (0.5)
    print ()
    print ()
    print(f"Eine zufällige Zahl wurde generiert.")
    time.sleep (0.5)
    print ()
    print ()
    print ()
    print ()


    while True:
        eingabe = int(input(f"Gib deine Zahl zwischen 0-50 an: "))

        if eingabe == ValueError:
            print (f"Bitte gib eine Zahl ein!")
            print (f"Programm wird beendet.")
            time.sleep (0.5)
            break


        if geheimzahl > eingabe:
            differenz= geheimzahl - eingabe
            time.sleep (0.2)
            print (f"Deine Zahl ist zu klein.")
            versuch += 1
        elif geheimzahl < eingabe:
            time.sleep (0.2)
            print (f"Deine Zahl ist zu groß.")
            versuch += 1
        else:
            time.sleep (0.2)
            print (f"Deine Zahl ist richtig!")
            time.sleep (0.5)
            print()
            print()
            break


        print (f"Versuch Nummer: {versuch}")
        print ()
        print ()


        if versuch == 5:
            print ()
            print ()
            print ("Zu viele Versuche!")
            print (f"Die richtige Zahl wäre {geheimzahl}")
            print ("Game Over.")
            print ()
            print ()
            break
def spiel_starten_schwer (): 
    geheimzahl= random.randint (0, 100)
    versuch= 0
    time.sleep (0.5)
    print ()
    print ()
    print(f"Eine zufällige Zahl wurde generiert.")
    time.sleep (0.5)
    print ()
    print ()
    print ()
    print ()


    while True:
        eingabe = int(input(f"Gib deine Zahl zwischen 0-100 an: "))

        if eingabe == ValueError:
            print (f"Bitte gib eine Zahl ein!")
            print (f"Programm wird beendet.")
            time.sleep (0.5)
            break


        if geheimzahl > eingabe:
            time.sleep (0.2)
            print (f"Deine Zahl ist zu klein.")
            versuch += 1
        elif geheimzahl < eingabe:
            time.sleep (0.2)
            print (f"Deine Zahl ist zu groß.")
            versuch += 1
        else:
            time.sleep (0.2)
            print (f"Deine Zahl ist richtig!")
            time.sleep (0.5)
            print()
            print()
            break


        print (f"Versuch Nummer: {versuch}")
        print ()
        print ()


        if versuch == 7:
            print ()
            print ()
            print ("Zu viele Versuche!")
            print (f"Die richtige Zahl wäre {geheimzahl}")
            print ("Game Over.")
            print ()
            print ()
            break



schwierigkeit= input(f"""Welche Schwierigkeitsstufe möchtest du spielen?
        1. Leicht: Zahl (0-10) mit 3 Versuche.
        2. Mittel: Zahl (0-50) mit 5 Versuche.
        3. Schwer: Zahl (0-100) mit 7 versuche.
        4. Beenden  
        Deine Eingabe:  """)



while True:
    if schwierigkeit == "1" or schwierigkeit.lower () == "leicht":
        print()
        print()
        print (f"Spiel mit Schwierigkeitsfaktor --> Leicht <-- wird gestartet... ")
        time.sleep (0.5)
        print()
        print()
        spiel_starten_leicht ()
        print()
    elif schwierigkeit == "2" or schwierigkeit.lower () == "mittel":
        print()
        print()
        print (f"Spiel mit Schwierigkeitsfaktor --> Mittel <-- wird gestartet... ")
        time.sleep (0.5)
        print()
        print()
        spiel_starten_mittel ()
        print()
    elif schwierigkeit == "3" or schwierigkeit.lower () == "schwer":
        print()
        print()
        print (f"Spiel mit Schwierigkeitsfaktor --> Schwer <-- wird gestartet... ")
        time.sleep (0.5)
        print()
        print()
        spiel_starten_schwer ()
        print()
    elif schwierigkeit == "4" or schwierigkeit.lower () == "beenden":
        print(f"Spiel wird beendet...")
        print()
        time.sleep (0.5)
        time.sleep (0.5)
        break
    print()
    question= input("Möchtest du eine neue Runde spielen? ")
    if question.lower () == "ja":
            print()
            schwierigkeit= input(f"""welche schwierigkeitsstufe möchtest du spielen?
        1. Leicht: Zahl (0-10) mit 3 Versuche.
        2. Mittel: Zahl (0-50) mit 5 Versuche.
        3. Schwer: Zahl (0-100) mit 7 versuche.
        4. Beenden
        Deine Eingabe:  """)
            continue
    else:
        print(f"Spiel wird beendet...")
        print()
        time.sleep (0.5)
        time.sleep (0.5)
        break

            

        

    

    


    









    

