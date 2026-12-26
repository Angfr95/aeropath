# 🛩️ AeroPath

**Plateforme d'apprentissage pour l'aviation** — Entraînement à la théorie des licences PPL, LAPL, CPL, IR et ATPL, en complément de la formation en DTO/ATO.

> "Le chemin le plus court entre deux points n'est pas toujours une ligne droite, mais une spirale d'apprentissage."

---

## 🌐 Production

| Service | URL |
|---------|-----|
| **Site** | [https://aeropath.ultizion.com](https://aeropath.ultizion.com) |

> ⚠️ Le site force HTTPS. Tout accès HTTP est redirigé automatiquement vers HTTPS.

---

## 📋 Table des matières

- [Architecture](#architecture)
- [Stack technique](#stack-technique)
- [Prérequis](#prérequis)
- [Démarrage rapide](#démarrage-rapide)
- [Docker Compose](#docker-compose)
- [API](#api)
- [Tests](#tests)
- [Contenu pédagogique](#contenu-pédagogique)
- [Déploiement AWS](#déploiement-aws)
- [Déploiement Kubernetes](#déploiement-kubernetes)
- [CI/CD](#cicd)
- [Sécurité](#sécurité)
- [Contribuer](#contribuer)

---

## 🏗️ Architecture

```
 Navigateur ──HTTPS──► nginx ──┬──► fichiers statiques (SPA React compilée)
                               └──► API Gateway (Go, Gin) ──► PostgreSQL
                                     ├─ auth (JWT en cookie httpOnly)
                                     ├─ leçons, questions, examens, épreuves PPL
                                     ├─ recommandations (calculées à la demande)
                                     └─ WebSocket (/api/ws)
```

Une seule application Go et une base PostgreSQL. Le contenu des cours est écrit en JSON (`content/fr/`), validé puis converti en SQL par `scripts/seed/*_content.py`.

---

## 🛠️ Stack technique

| Couche | Technologie | Usage |
|--------|------------|-------|
| **Backend** | Go 1.26, Gin | API REST, WebSocket (gorilla/websocket) |
| **Base de données** | PostgreSQL 16 (pgx) | Comptes, contenu, historique |
| **Frontend** | React, Vite, TypeScript, Tailwind | SPA (`web/frontend-react`) |
| **Contenu** | JSON + générateurs Python | Cours et questions FR/EN, SVG |
| **Auth** | JWT HMAC-SHA256 | Cookie httpOnly |
| **Serveur web** | nginx | TLS, fichiers statiques, proxy API |
| **CI/CD** | GitHub Actions | Tests, build, déploiement sur VM |

---

## 📦 Prérequis

- [Go 1.26+](https://go.dev/dl/)
- [Node.js 22](https://nodejs.org/) (frontend)
- [Python 3.13](https://www.python.org/) (génération et tests du contenu)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (PostgreSQL local)

---

## 🚀 Démarrage rapide

```bash
# 1. PostgreSQL local (port 55432), migrations appliquées à la création du volume
docker compose -f compose.local.yml up -d

# 2. Configuration : copier .env.example en .env, puis renseigner
#    DATABASE_URL=postgres://aeropath:aeropath_local@localhost:55432/aeropath?sslmode=disable
#    JWT_SECRET=<au moins 32 caractères>  PORT=8080

# 3. API
go run ./cmd/api-gateway

# 4. Frontend (autre terminal)
cd web/frontend-react && npm install && npm run dev
```

L'API est accessible sur `http://localhost:8080`.

### Commandes Makefile

```bash
make dev           # Lance l'API
make build         # Compile l'API
make test          # Tests Go
make test/cover    # Tests Go avec couverture
make lint          # golangci-lint
make ci            # tidy, vet, fmt, test, build
```

---

## 🌍 Langues et unités

L'interface existe en français, anglais, espagnol, chinois, allemand et italien. Toutes les licences (PPL, LAPL, IR, CPL et ATPL) se lisent en entier (cours, quiz, examens blancs, dessins) en français, anglais, espagnol et chinois ; en allemand et en italien, les cours s'affichent en anglais avec un avis. Chaque lecteur garde les unités de l'examen, suivies de leur équivalent dans les siennes.

```bash
psql "$DATABASE_URL" -f scripts/migrations/008_content_translations.sql   # une fois, sur une base existante
psql "$DATABASE_URL" -f scripts/seed/ppl_content.sql                      # contenu français et anglais
psql "$DATABASE_URL" -f scripts/seed/ppl_es.sql                           # puis une langue (ppl_zh.sql, lapl_es.sql, cpl_es.sql…)
```

Les traductions sont dans `content/i18n/<langue>` ; `python scripts/seed/translations.py` explique comment en ajouter une.

---

## 🐳 Docker Compose

`docker-compose.yml` décrit la production : **nginx**, **api-gateway** (image `ghcr.io/angfr95/aeropath-api`) et **postgres**. `compose.local.yml` ne lance que PostgreSQL pour le développement.

---

## 📖 API

### Authentification

```bash
# Inscription (pose le cookie httpOnly "token")
curl -X POST http://localhost:8080/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"pilote@example.com","password":"monmotdepasse","lang":"fr"}'

# Connexion
curl -X POST http://localhost:8080/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"pilote@example.com","password":"monmotdepasse"}'
```

Connexion et inscription : 10 essais d'affilée, puis 12 par minute et par adresse IP.

### Endpoints principaux

La liste complète est dans `cmd/api-gateway/main.go` et sur `/swagger/index.html`.

| Méthode | Path | Description | Auth |
|---------|------|-------------|------|
| `POST` | `/auth/register`, `/auth/login`, `/auth/logout` | Compte | ❌ |
| `GET` | `/api/me` | Profil connecté | ✅ |
| `PATCH` | `/api/me/lang` | Changer de langue | ✅ |
| `GET` | `/api/lessons`, `/api/lessons/:id` | Leçons | ❌ |
| `GET` | `/api/lessons/:id/quiz` | Quiz de leçon | ❌ |
| `GET` | `/api/questions`, `/api/questions/random`, `/api/questions/search?q=` | Questions (sans réponses) | ❌ |
| `POST` | `/api/questions/answer` | Corriger une réponse (enregistrée si connecté) | optionnel |
| `GET` | `/api/exam/:theme` | Examen par thème | optionnel |
| `POST` | `/api/exam/submit` | Soumettre un examen | optionnel |
| `GET` | `/api/ppl/exam-papers`, `/api/ppl/exam-papers/:subject` | Épreuves blanches PPL au format DGAC ; de même sous `/api/lapl/` | ❌ |
| `GET` | `/api/history`, `/api/stats` | Historique et statistiques personnelles | ✅ |
| `GET` | `/api/recommendations` | Recommandations | ✅ |
| `GET` | `/api/admin/stats` | Statistiques globales | admin |
| `POST/PUT/DELETE` | `/api/lessons`, `/api/questions` | Édition du contenu | admin |
| `GET` | `/api/ws` | WebSocket | ✅ |
| `GET` | `/health` | Healthcheck | ❌ |

### WebSocket

```javascript
const ws = new WebSocket('wss://aeropath.ultizion.com/api/ws'); // même origine, cookie de session
ws.send(JSON.stringify({ type: 'room:join', payload: { room: 'exam:123' } }));
// Les rooms "user:<id>" sont privées : seul l'élève concerné peut s'y abonner.
```

---

## 🧪 Tests

```bash
# Go (tests unitaires ; ceux des dépôts PostgreSQL sont ignorés sans DATABASE_URL)
go test ./...

# Frontend : typage et tests
cd web/frontend-react && npm run typecheck && npm test

# Contenu pédagogique : faits corrigés, formats d'examen, illustrations
python -m unittest discover -s scripts/seed -p "test_*.py"
```

---

## 📚 Contenu pédagogique

Les cours sont dans `content/fr/<licence>/<matière>/*.json`. Après une modification, régénérer le SQL de la licence (le LAPL est dérivé du PPL). Pour CPL, IR et ATPL, la source est le module Python de `scripts/seed/<licence>/` : la commande réécrit le JSON.

```bash
cd scripts/seed
python ppl_content.py && python lapl_content.py
python cpl_content.py; python ir_content.py; python atpl_content.py
```

Schémas et annexes : commandes dans `docs/ppl-content.md`.

Ajouter toujours les nouvelles questions **en fin de chapitre** : l'identifiant d'une question dépend de sa position. État de préparation à l'examen et plan de couverture : `docs/licences/exam-readiness-2026-12-20.md`.

---

## ☁️ Déploiement AWS

> ℹ️ Chemin de déploiement **non utilisé** par la production actuelle, qui passe par le workflow CD et une VM (voir [CI/CD](#cicd)). Les sections AWS/EKS et Kubernetes décrivent une infrastructure prévue au départ (Redis, NATS, ClickHouse…) dont l'application n'a plus besoin.

L'infrastructure AWS est gérée avec **Terraform** et déploie sur **EKS (Elastic Kubernetes Service)**.

### Architecture AWS

```
┌─────────────────────────────────────────────────────┐
│                    AWS Cloud                         │
│                                                      │
│  ┌──────────────────────────────────────────────┐   │
│  │  VPC (10.0.0.0/16)                           │   │
│  │  ┌──────────────────────────────────────┐    │   │
│  │  │  EKS Cluster (Kubernetes 1.30)       │    │   │
│  │  │  ┌──────────┐  ┌──────────┐         │    │   │
│  │  │  │ API      │  │ Worker   │         │    │   │
│  │  │  │ Gateway  │  │ (x2)     │         │    │   │
│  │  │  │ (x3)     │  │          │         │    │   │
│  │  │  └──────────┘  └──────────┘         │    │   │
│  │  │  ┌──────────┐  ┌──────────┐         │    │   │
│  │  │  │ Jaeger   │  │Prometheus│         │    │   │
│  │  │  └──────────┘  └──────────┘         │    │   │
│  │  └──────────────────────────────────────┘    │   │
│  │  ┌──────────────┐  ┌──────────────────┐      │   │
│  │  │ RDS PostgreSQL│  │ ElastiCache Redis│      │   │
│  │  │ (db.t3.medium)│  │ (cache.t3.micro) │      │   │
│  │  └──────────────┘  └──────────────────┘      │   │
│  └──────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────┘
```

### Ressources AWS créées

| Service | Ressource | Spécifications |
|---------|-----------|----------------|
| **Réseau** | VPC | 10.0.0.0/16, 3 AZ, NAT Gateway |
| **Base de données** | RDS PostgreSQL 16 | db.t3.medium, 20GB gp3, backup 7j |
| **Cache** | ElastiCache Redis 7 | cache.t3.micro |
| **Kubernetes** | EKS 1.30 | 2-6 nodes t3.medium |
| **Registry** | ECR | repository api |

### Déploiement

**Prérequis :** AWS CLI configuré (`aws configure`) + Terraform installé

```bash
# Déploiement automatique (tout-en-un)
cd deployments/aws
chmod +x deploy.sh
./deploy.sh

# Ou étape par étape :
terraform init
terraform apply -var="db_password=monMotDePasse"
```

Le script `deploy.sh` fait automatiquement :
1. ✅ Crée l'infrastructure (VPC, RDS, Redis, EKS, ECR)
2. ✅ Build & push les images Docker sur ECR
3. ✅ Configure kubectl
4. ✅ Déploie les manifests Kubernetes
5. ✅ Vérifie que tout est opérationnel

### Monitoring après déploiement

```bash
# Prometheus
kubectl port-forward -n aeropath svc/prometheus 9090:9090

# Grafana
kubectl port-forward -n aeropath svc/grafana 3000:3000

# Jaeger
kubectl port-forward -n aeropath svc/jaeger 16686:16686
```

---

## ☸️ Déploiement Kubernetes (générique)

Les manifests Kubernetes sont dans le dossier `k8s/` :

```bash
# Appliquer les manifests
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/secrets.yaml
kubectl apply -f k8s/infrastructure.yaml
kubectl apply -f k8s/api-gateway.yaml
kubectl apply -f k8s/ingress.yaml

# Vérifier l'état
kubectl get pods -n aeropath -w
kubectl get svc -n aeropath
```

### Architecture K8s

- **API Gateway** : 3 réplicas (HPA : 3-10 pods, CPU 70%)
- **Redis** : 1 replica
- **NATS** : 3 replicas (JetStream activé)
- **ClickHouse** : StatefulSet (10GB storage)
- **Prometheus** : Auto-scraping via annotations
- **Jaeger** : Tracing distribué
- **Ingress** : TLS avec Let's Encrypt

---

## 🔄 CI/CD

### CI (`.github/workflows/ci.yml`)

Déclenchée sur `push` (main, develop) et sur les pull requests vers main :

1. **Lint** : golangci-lint
2. **Test** : tests Go
3. **Contenu** : tests Python du contenu pédagogique
4. **Frontend** : typage et tests
5. **Build** : compilation de l'API (après les quatre jobs précédents)
6. **Docker** : image API poussée sur GitHub Container Registry (push sur main)

### CD (`.github/workflows/cd.yml`)

Lancement manuel (`workflow_dispatch`) depuis main. Le workflow construit l'image `ghcr.io/angfr95/aeropath-api:<sha>`, puis exécute `deployments/aws/deploy-existing-vm.sh` sur la VM :

- sauvegarde de la base ;
- import du contenu dans une transaction qui vérifie que les données des élèves sont intactes ;
- API candidate vérifiée sur `/health`, puis bascule de l'API et de nginx ;
- retour arrière automatique en cas d'échec.

Secrets requis : `DEPLOY_HOST`, `DEPLOY_USER`, `DEPLOY_SSH_KEY`, `DEPLOY_PORT`.

---

## 🔒 Sécurité

- **Authentification** : JWT HMAC-SHA256 en cookie httpOnly (SameSite=Lax). L'API refuse de démarrer si `JWT_SECRET` fait moins de 32 caractères.
- **Rôles** : routes admin contrôlées en base à chaque requête (`RequireAdmin`).
- **Rate limiting** : connexion et inscription limitées à 12 essais par minute par IP. Seuls les proxys de `TRUSTED_PROXIES` (par défaut : boucle locale et réseaux privés) peuvent fixer l'IP client.
- **WebSocket** : même origine obligatoire pour les navigateurs, rooms `user:<id>` privées.
- **SQL** : requêtes paramétrées (pgx).
- **nginx** : HSTS, `nosniff`, `X-Frame-Options`, `Referrer-Policy` sur toutes les réponses.

---

## 🤝 Contribuer

1. Fork le projet
2. Crée une branche (`git checkout -b feature/ma-feature`)
3. Commit (`git commit -m 'feat: ajoute ma feature'`)
4. Push (`git push origin feature/ma-feature`)
5. Ouvre une Pull Request

### Conventions de code

- Suivre [Effective Go](https://go.dev/doc/effective_go)
- Tests obligatoires pour toute nouvelle feature
- Documenter les handlers avec des commentaires DDIA
- Utiliser `gofmt` avant chaque commit

---

## 📚 Références

- [DDIA - Designing Data-Intensive Applications](https://dataintensive.net/)
- [Go Documentation](https://go.dev/doc/)
- [Gin Web Framework](https://gin-gonic.com/)
- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [AWS EKS](https://aws.amazon.com/eks/)

---

## 📄 Licence

MIT License — Voir [LICENSE](LICENSE) pour plus de détails.
