# AWS REST API — Exercice 1

Voici l'URL du point de terminaison (endpoint) de l'API REST

- https://xwtvfab049.execute-api.eu-west-3.amazonaws.com/test/items
## Présentation

Ce projet est réalisé dans le cadre de la formation Python AWS.

L'objectif est de créer une API REST en Python en utilisant Amazon API Gateway et AWS Lambda, selon une architecture serverless.

## Technologies utilisées

- Python 3.12
- AWS Lambda
- Amazon API Gateway
- Bruno
- PyCharm
- Git et GitHub

## Architecture

Bruno → Amazon API Gateway → AWS Lambda

## Méthodes HTTP

| Méthode | Description |
|---|---|
| GET | Consulter des données |
| POST | Ajouter des données |
| PUT | Modifier des données |
| DELETE | Supprimer des données |

## Tutoriel de référence

[Building REST API with AWS Gateway and Python](https://www.moesif.com/blog/technical/api-development/Building-Rest-API-With-AWS-Gateway-And-Python/)

## État du projet

## Déploiement AWS

- Région : Europe (Paris) — eu-west-3
- Fonction Lambda : aws-rest-api-exercice-1
- API REST : aws-rest-api-exercice-1
- Intégration : proxy Lambda
- Étape de déploiement : test
- Ressource : /items

## Tests avec Bruno

| Méthode | Ressource | Action | Résultat |
|---|---|---|---|
| GET | /items | Consulter les articles | 200 OK |
| POST | /items | Ajouter un article | 200 OK |
| PUT | /items | Modifier un article | 200 OK |
| DELETE | /items | Supprimer un article | 200 OK |

## Limites

Les données sont stockées en mémoire dans la fonction Lambda.
Leur persistance entre les exécutions n'est pas garantie.

Cette API est destinée à un exercice pédagogique et utilise
uniquement des données fictives.

## État du projet

Développement, déploiement AWS et tests Bruno terminés.