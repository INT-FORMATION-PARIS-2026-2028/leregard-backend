# LeRegard - Backend

API REST du journal en ligne **LeRegard**.

## Stack technique

- **Langage / Framework :** Python, Django REST Framework (DRF)
- **Base de données :** PostgreSQL
- **Authentification et permissions :** JWT, rôles (Lecteurs, Journalistes, Rédacteurs, Admins)
- **Paiements :** Stripe / PayPal
- **Sécurité :** SSL/HTTPS, protection contre les injections, anti-force brute, limitation de débit
- **Architecture :** monolithe modulaire, un seul projet Django et une application Django par domaine métier

Le frontend se trouve dans le dépôt `leregard-frontend`.

## Récupérer le projet

```bash
git clone https://github.com/INT-FORMATION-PARIS-2026-2028/leregard-backend.git
cd leregard-backend
git switch feature
```

## Démarrer avec Docker

```bash
cp .env.example .env      # puis remplacer les valeurs "change-me"
docker compose up --build
```

Ouvrir http://localhost:8000 : l'API répond `{"message": "Bienvenue sur l'API LeRegard"}`.

Arrêter : `Ctrl + C`, puis `docker compose down`.

## Base de données

La configuration se fait uniquement par le fichier `.env` (jamais envoyé sur Git) :

| Variable | Rôle | Valeur en développement |
|---|---|---|
| `POSTGRES_DB` | Nom de la base | `leregard` |
| `POSTGRES_USER` | Utilisateur | `leregard` |
| `POSTGRES_PASSWORD` | Mot de passe | à choisir |
| `POSTGRES_HOST` | Hôte | `db` avec Docker, `localhost` sans Docker |
| `POSTGRES_PORT` | Port | `5432` |

Le service `db` de `docker-compose.yml` lit ces mêmes variables pour créer la base au premier démarrage.
Les données sont conservées dans le volume Docker `postgres_data`.

Se connecter à la base depuis un outil externe : hôte `localhost`, port `5432`, mêmes identifiants.

## Commandes utiles

| Commande | Rôle |
|---|---|
| `docker compose up --build` | Construire et lancer l'API et la base |
| `docker compose exec api python manage.py makemigrations` | Créer les migrations |
| `docker compose exec api python manage.py migrate` | Appliquer les migrations |
| `docker compose exec api python manage.py createsuperuser` | Créer un administrateur |
| `docker compose exec api python manage.py test` | Lancer les tests |
| `docker compose exec db psql -U leregard -d leregard` | Ouvrir la console PostgreSQL |
| `docker compose down` | Arrêter les conteneurs (les données restent) |
| `docker compose down -v` | Arrêter et effacer la base |

## Branches

| Branche | Rôle | Qui fusionne |
|---|---|---|
| `main` | Branche de référence, identique à `production` | Chef de projet |
| `production` | Version validée avec le client | Chef de projet |
| `develop` | Pré-production, validée en réunion d'équipe | Chef de projet |
| `feature` | Travail validé au sein de l'équipe | Responsable d'équipe |
| `feat/LER-xx-description` | Branche personnelle, une par ticket Jira | Son auteur |

On ne pousse jamais directement sur `main`, `production`, `develop` ou `feature` : tout passe par une pull request.
