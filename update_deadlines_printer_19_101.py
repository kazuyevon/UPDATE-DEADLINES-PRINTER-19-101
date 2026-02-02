import requests
import time
import csv
import sys
import os
from datetime import datetime
import json
from login_ing import get_login

# Boucle infinie pour surveiller et mettre à jour les délais de manière continue
while True:
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Début de la vérification...")
    
    # Récupération/Rafraîchissement des en-têtes d'authentification à chaque passage
    headers = get_login()
    if headers is None:
        print("Problème de login : impossible de récupérer les jetons d'accès. Nouvelle tentative dans 10 minutes...")
        time.sleep(600)
        continue
    
    # --- Traitement de l'atelier 19 ---
    url_search = "https://api.imprimerie-europeenne.com/v1/workshop/saxoprint?search=&page=1&order=-updated_at&limit=10000"
    response_search = requests.get(url_search, headers=headers)
    response_product_data = response_search.json()["data"]
    
    for line in response_product_data:
        # Si le délai de production est nul ou négatif, on le réinitialise
        if line['time_limit'] <= 0:
            print(f"Mise à jour atelier Atelier 19 (ID: {line['id']}) - Alias: {line['time_alias']}")
            id = line['id']
            url_delai = f"https://api.imprimerie-europeenne.com/v1/workshop/saxoprint/{id}"
            
            # Définition du délai par défaut en fonction de l'alias du délai
            if line['time_alias'] == "Standard" or line['time_alias'] == "Standard+":
                delai = 5
            elif line['time_alias'] == "Express" or line['time_alias'] == "Express+":
                delai = 3
            elif line['time_alias'] == "Overnight":
                delai = 2
            else:
                delai = 5 # Valeur par défaut
                
            json_data = {"time_limit": delai}
            json_str = json.dumps(json_data)
            # Mise à jour du délai via l'API
            update_delai = requests.put(url_delai, headers=headers, data=json_str)

    # --- Traitement de l'atelier 101 ---
    url_search2 = "https://api.imprimerie-europeenne.com/v1/workshop/saxoprint-seren?search=&page=1&order=-updated_at&limit=10000"
    response_search2 = requests.get(url_search2, headers=headers)
    response_product_data2 = response_search2.json()["data"]
    
    for line in response_product_data2:
        # Si le délai de production est nul ou négatif, on le réinitialise
        if line['time_limit'] <= 0:
            print(f"Mise à jour atelier Atelier 101 (ID: {line['id']}) - Alias: {line['time_alias']}")
            id = line['id']
            url_delai = f"https://api.imprimerie-europeenne.com/v1/workshop/saxoprint-seren/{id}"
            
            # Définition du délai par défaut en fonction de l'alias du délai
            if line['time_alias'] == "Standard" or line['time_alias'] == "Standard+":
                delai = 5
            elif line['time_alias'] == "Express" or line['time_alias'] == "Express+":
                delai = 3
            elif line['time_alias'] == "Overnight":
                delai = 2
            else:
                delai = 5 # Valeur par défaut
                
            json_data = {"time_limit": delai}
            json_str = json.dumps(json_data)
            # Mise à jour du délai via l'API
            update_delai = requests.put(url_delai, headers=headers, data=json_str)
            
    # Pause de 10 minutes avant la prochaine vérification
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Vérification terminée. Pause de 10 minutes...")
    time.sleep(600)

    
    