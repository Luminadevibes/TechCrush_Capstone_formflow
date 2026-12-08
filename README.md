# FormFlow

**A Dockerized three-tier form submission application built with HTML, CSS, JavaScript, Python Flask, and PostgreSQL.**

FormFlow allows users to submit information through a web interface. The backend processes and validates submissions, while PostgreSQL stores the records.

## 1. Architecture

The application is divided into three tiers:

| Tier | Technology | Responsibility |
|---|---|---|
| Frontend | HTML, CSS, JavaScript, Nginx | Displays the form and communicates with the API |
| Backend | Python Flask, Gunicorn, Psycopg | Validates submissions and handles API requests |
| Database | PostgreSQL 16 | Stores submitted form records |

Nginx also acts as a reverse proxy, forwarding `/api/` requests to the backend.

## 2. Project Structure

```text
formflow-capstone/
├── frontend/
│   ├── Dockerfile
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── nginx.conf
├── backend/
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
├── docs/
│   └── Screenshots/
├── .github/
│   └── workflows/
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## 3. Technology Stack

- **Docker:** Packages application components into containers.
- **Docker Compose:** Defines and runs the three services.
- **Nginx:** Serves the frontend and forwards API requests.
- **Python Flask:** Provides the backend REST API.
- **PostgreSQL:** Stores form submissions.
- **Docker Hub:** Stores versioned container images.
- **GitHub:** Hosts the project source code and CI/CD workflow.
- **Microsoft Azure:** Planned cloud deployment environment.

## 4. Local Setup

### Prerequisites

- Docker Desktop
- Git
- A web browser

### Configure environment variables

Create a `.env` file in the project root using the example file:

```env
DB_PASSWORD=your_strong_local_password
```

Do not commit `.env` to GitHub. The `.env.example` file provides a placeholder.

### Build and start the application

```bash
docker compose up --build -d
```

### Check running containers

```bash
docker compose ps
```

### Access the application

Open:

`http://localhost`

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Checks backend health |
| GET | `/api/submissions` | Retrieves submitted forms |
| POST | `/api/submissions` | Creates a new form submission |

All required fields — name, email and message — must be supplied when creating a submission.

## 6. Docker Image Versioning

The frontend and backend images use version tags rather than relying only on `latest`.

Example image references:

```text
luminadevibes/formflow-frontend:v1.0.0
luminadevibes/formflow-backend:v1.0.0
```

Version tags identify the application image used for a particular release and support controlled deployment and rollback.

## 7. Security and Configuration

- Database credentials are supplied through environment variables.
- The local `.env` file is excluded from Git.
- The database is not directly exposed through a published host port.
- The backend is accessed through the Nginx reverse proxy.
- Production deployment credentials will be managed separately from source code.

## 8. Deployment and CI/CD

**Deployment status:** In progress.

The planned production environment uses an Ubuntu Linux virtual machine on Microsoft Azure.

The deployment workflow will use GitHub Actions to build and publish versioned Docker images to Docker Hub and deploy them to the Linux VM.

The production deployment and rollback procedures will be documented after implementation and testing.

## 9. Project Evidence

Screenshots, configuration evidence, deployment results and testing records are maintained in:

`docs/Screenshots/`

## 10. Project Author

**Adeyi Mary Mayomikun**

TechCrush Cloud Computing and DevOps Bootcamp Capstone Project.