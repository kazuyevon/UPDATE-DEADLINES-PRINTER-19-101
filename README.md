# Mise à jour des Délais Ateliers 19 et 101

Ce script permet de surveiller et de corriger automatiquement les délais de production de deux ateliers partenaires (Atelier 19 et Atelier 101) via l'API.

## Problématique Métier

Il arrivait que parfois, ces ateliers modifiaient drastiquement leurs délais pour des périodes particulières. Cela créait parfois des erreurs avec un **délai de 0 jour**. 

Dans ces conditions, le système pouvait indiquer qu'il est possible de commander aujourd'hui pour recevoir le produit le jour même. Pour des commandes importantes (par exemple, 5000 flyers), une telle réactivité est matériellement impossible. 

Ce script intervient pour détecter ces délais aberrants (inférieurs ou égaux à 0) et les réinitialiser à des valeurs standard sécurisées en fonction du type de prestation (Standard, Express, Overnight).

## Fonctionnement

Le script boucle indéfiniment (avec une pause de 10 minutes entre chaque passage) et effectue les actions suivantes :
1. Se connecte à l'API via le module `login_ing`.
2. Récupère la liste des produits pour les ateliers 19 et 101.
3. Pour chaque produit dont le `time_limit` est $\le 0$ :
   - Détermine le nouveau délai en fonction de l'alias (`Standard`, `Express`, etc.).
   - Met à jour le délai via une requête PUT sur l'API.
4. Log l'activité dans la console avec horodatage.

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Les identifiants de connexion doivent être renseignés dans un fichier `config.data` (exclu du versioning pour des raisons de sécurité).
