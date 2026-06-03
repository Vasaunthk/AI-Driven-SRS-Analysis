# Requirement Change Analysis V6 — Project Status & Roadmap

This document outlines the architecture blocks completely implemented in the current build, alongside pending tasks required to push the platform to a full production release.

---

## ✅ Implemented Features & Modules

### 1. Multi-Tenant Architecture & Security
*   **Fully Functional User Authentication**: Sign Up, Login, and secure session handling using JWT (JSON Web Tokens).
*   **Strict Data Isolation**: Backend Database (SQLite) redesigned to bind all `AnalysisHistory` records exclusively to the active `user_id`. Users cannot see or access other tenants' history.
*   **SPA State Integrity**: Robust frontend mechanisms that securely scrub local storage, wipe DOM state, and clear tokens upon logging out, preventing "ghost data" leakage between shared browser sessions.

### 2. User Profile Management
*   **Secure Profile Dashboard**: Access via the top-navigation Avatar.
*   **Password Operations**: Integrated secure, logged-in password changes supported by bcrypt hashing on the backend.
*   **Account Termination ("Danger Zone")**: Users can irreversibly close their accounts. The backend leverages SQLAlchemy `Cascade Delete` to wipe all associated database history automatically if an account is terminated.

### 3. Frontend UI/UX (Single Page Application)
*   **Seamless Navigation**: Instant, no-reload toggling between Dashboard, Upload, Results, History, and Profile pages.
*   **Dynamic Dashboard**: Live requirement statistics covering project risk, total analyses, and active project distributions.
*   **Modern Aesthetics**: Glassmorphism and themed linear-gradient UI, following modern V6 UX guidelines.

### 4. Core Backend Microservices
*   **Analysis Endpoints**: FastAPI pathways designed to ingest multiple SRS documents (old vs. new) along with project metadata (Complexity, Team Size, Sprint Velocity).
*   **History Table Tracking**: Automatic logging of risk factors, date, and project names immediately following analysis execution.

---

## 🚀 Yet To Be Done (Pending Integration)

### 1. Activate Live AI Analysis Engine
*   **Current State**: The backend relies on mocked internal extraction or fallback algorithms. 
*   **Action Required**: Insert a valid `OPENAI_API_KEY` into `backend/.env`. The core `nlp_engine.py` needs to be connected directly to an LLM to accurately execute robust semantic comparisons (Added, Deleted, Modified) between the SRS documents.

### 2. Configure Live SMTP Email Server
*   **Current State**: The "Forgot Password" code dispatch relies on placeholder environmental variables (`MAIL_USERNAME="youremail@gmail.com"`).
*   **Action Required**: Configure an active SMTP/Google App Password in `backend/.env` to successfully dispatch real password-reset verification codes to user emails.

### 3. Production Database Migration
*   **Current State**: Utilizing local file-based `srs_db.sqlite`. Highly efficient for current staging, but prone to table-locks under heavy concurrent user stress.
*   **Action Required**: Migrate connection strings to a networked relation database engine like `PostgreSQL` prior to massive multi-tenant onboarding.

### 4. Production Web Server Deployment
*   **Current State**: Running via `uvicorn app.main:app` and `python temp_server.py`.
*   **Action Required**: Shift from development modes to a production container (e.g., Dockerizing the fastAPI app with Gunicorn workers) and reverse-proxying the frontend via Nginx with strict HTTPS/SSL certification to protect JWT transit.
