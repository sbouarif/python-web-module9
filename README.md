# 📦 Project Setup

---

# 🧩 1. Install Homebrew (Mac Only)

> Skip this step if you're on Windows.

Homebrew is a package manager for macOS.  
You’ll use it to easily install Git, Python, Docker, etc.

**Install Homebrew:**

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

**Verify Homebrew:**

```bash
brew --version
```

If you see a version number, you're good to go.

---

# 🧩 2. Install and Configure Git

## Install Git

- **MacOS (using Homebrew)**

```bash
brew install git
```

- **Windows**

Download and install [Git for Windows](https://git-scm.com/download/win).  
Accept the default options during installation.

**Verify Git:**

```bash
git --version
```

---

## Configure Git Globals

Set your name and email so Git tracks your commits properly:

```bash
git config --global user.name "Your Name"
git config --global user.email "your_email@example.com"
```

Confirm the settings:

```bash
git config --list
```

---

## Generate SSH Keys and Connect to GitHub

> Only do this once per machine.

1. Generate a new SSH key:

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

(Press Enter at all prompts.)

2. Start the SSH agent:

```bash
eval "$(ssh-agent -s)"
```

3. Add the SSH private key to the agent:

```bash
ssh-add ~/.ssh/id_ed25519
```

4. Copy your SSH public key:

- **Mac/Linux:**

```bash
cat ~/.ssh/id_ed25519.pub | pbcopy
```

- **Windows (Git Bash):**

```bash
cat ~/.ssh/id_ed25519.pub | clip
```

5. Add the key to your GitHub account:
   - Go to [GitHub SSH Settings](https://github.com/settings/keys)
   - Click **New SSH Key**, paste the key, save.

6. Test the connection:

```bash
ssh -T git@github.com
```

You should see a success message.

---

# 🧩 3. Clone the Repository

Now you can safely clone the course project:

```bash
git clone <repository-url>
cd <repository-directory>
```

---

# 🛠️ 4. Install Python 3.10+

## Install Python

- **MacOS (Homebrew)**

```bash
brew install python
```

- **Windows**

Download and install [Python for Windows](https://www.python.org/downloads/).  
✅ Make sure you **check the box** `Add Python to PATH` during setup.

**Verify Python:**

```bash
python3 --version
```
or
```bash
python --version
```

---

## Create and Activate a Virtual Environment

(Optional but recommended)

```bash
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate.bat  # Windows
```

### Install Required Packages

```bash
pip install -r requirements.txt
```

---

# 🐳 5. (Optional) Docker Setup

> Skip if Docker isn't used in this module.

## Install Docker

- [Install Docker Desktop for Mac](https://www.docker.com/products/docker-desktop/)
- [Install Docker Desktop for Windows](https://www.docker.com/products/docker-desktop/)

## Build Docker Image

```bash
docker build -t <image-name> .
```

## Run Docker Container

```bash
docker run -it --rm <image-name>
```

---

# 🚀 6. Running the Project

- **Without Docker**:

```bash
python main.py
```

(or update this if the main script is different.)

- **With Docker**:

```bash
docker run -it --rm <image-name>
```

---

# 📝 7. Submission Instructions

After finishing your work:

```bash
git add .
git commit -m "Complete Module X"
git push origin main
```

Then submit the GitHub repository link as instructed.

---

# 🔥 Useful Commands Cheat Sheet

| Action                         | Command                                          |
| ------------------------------- | ------------------------------------------------ |
| Install Homebrew (Mac)          | `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` |
| Install Git                     | `brew install git` or Git for Windows installer |
| Configure Git Global Username  | `git config --global user.name "Your Name"`      |
| Configure Git Global Email     | `git config --global user.email "you@example.com"` |
| Clone Repository                | `git clone <repo-url>`                          |
| Create Virtual Environment     | `python3 -m venv venv`                           |
| Activate Virtual Environment   | `source venv/bin/activate` / `venv\Scripts\activate.bat` |
| Install Python Packages        | `pip install -r requirements.txt`               |
| Build Docker Image              | `docker build -t <image-name> .`                |
| Run Docker Container            | `docker run -it --rm <image-name>`               |
| Push Code to GitHub             | `git add . && git commit -m "message" && git push` |

---

# 📋 Notes

- Install **Homebrew** first on Mac.
- Install and configure **Git** and **SSH** before cloning.
- Use **Python 3.10+** and **virtual environments** for Python projects.
- **Docker** is optional depending on the project.

---

# 📎 Quick Links

- [Homebrew](https://brew.sh/)
- [Git Downloads](https://git-scm.com/downloads)
- [Python Downloads](https://www.python.org/downloads/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [GitHub SSH Setup Guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)

---

# Module 10: Secure User Model and CI/CD Pipeline

## Project Overview

For Module 10, I enhanced my FastAPI application by implementing a secure user model using SQLAlchemy and Pydantic. The application includes password hashing and verification, user data validation, and database constraints to prevent duplicate usernames and email addresses.

I also implemented unit and integration tests and configured a GitHub Actions CI/CD pipeline to automatically test the application, scan the Docker image for vulnerabilities, and deploy it to Docker Hub.

## Running Tests Locally

The project uses pytest for unit and integration testing. Integration tests require a running PostgreSQL database.

**1. Start the Docker containers:**

```bash
docker compose up -d --build
```

**2. Run the unit and integration tests:**

```bash
docker compose exec -T web python -m pytest tests/unit/ tests/integration/ -q
```

**3. Stop the containers when finished:**

```bash
docker compose down
```

The tests cover password hashing and verification, Pydantic schema validation, user creation, and database uniqueness constraints.

## GitHub Actions CI/CD

The GitHub Actions workflow automatically runs when changes are pushed to the main branch.

The pipeline consists of three stages:

1. **Test:** Installs dependencies and runs automated tests using PostgreSQL.
2. **Security:** Builds and scans the Docker image for vulnerabilities using Trivy.
3. **Deploy:** Builds and pushes the Docker image to Docker Hub after the preceding stages succeed.

All three stages completed successfully in the Module 10 workflow.

## Docker Hub Deployment

**Docker Hub Repository:** https://hub.docker.com/r/sb2786/601_module9

**Pull the latest Docker image:**

```bash
docker pull sb2786/601_module9:latest
```

The Docker image is published for both AMD64 and ARM64 architectures.

## GitHub Repository

https://github.com/sbouarif/python-web-module9


## Module 11: Calculation Model and Validation

Module 11 expands the FastAPI calculator project by adding a SQLAlchemy Calculation model, Pydantic validation schemas, and a calculation factory pattern. This module focuses on the database and validation layers without adding new calculation database endpoints.

### Features

- SQLAlchemy Calculation model with id, a, b, type, result, and created_at fields.
- Pydantic CalculationCreate and CalculationRead schemas.
- Validation for invalid operation types, division by zero, and non-finite numbers.
- CalculationFactory supporting Add, Sub, Multiply, and Divide.
- Unit tests and PostgreSQL integration tests.
- GitHub Actions CI/CD pipeline for automated testing, security scanning, and Docker Hub deployment.

### Run Tests Locally

Start the application and PostgreSQL containers:

```bash
docker compose up -d --build
```

Run all unit and integration tests:

```bash
docker compose exec -T web python -m pytest tests/unit/ tests/integration/ -v
```

Run only the Module 11 unit tests:

```bash
docker compose exec -T web python -m pytest tests/unit/test_calculation.py -v
```

Run only the Module 11 PostgreSQL integration tests:

```bash
docker compose exec -T web python -m pytest tests/integration/test_calculation_database.py -v
```

Stop the containers:

```bash
docker compose down
```

### Docker Hub

Repository: https://hub.docker.com/r/sb2786/601_module9

Pull the Module 11 image:

```bash
docker pull sb2786/601_module9:module11
```

### GitHub Repository

Module 11 branch:
https://github.com/sbouarif/python-web-module9/tree/module11


## Module 12: User and Calculation Routes

Module 12 adds user registration and login, along with calculation BREAD routes. The routes use the existing SQLAlchemy models, Pydantic schemas, and calculation factory from Modules 10 and 11.

### Run the Application

Start Docker Desktop, then run:

```bash
docker compose up -d --build
```

Open http://localhost:8000/docs to test the routes using FastAPI's OpenAPI documentation.

### Available Routes

- `POST /users/register` - Register a new user
- `POST /users/login` - Verify a username and password
- `GET /calculations` - Browse saved calculations
- `GET /calculations/{calculation_id}` - Read a calculation
- `POST /calculations` - Save a calculation
- `PUT /calculations/{calculation_id}` - Edit a calculation
- `DELETE /calculations/{calculation_id}` - Delete a calculation

For registration, provide a username, valid email, and password of at least eight characters. To log in, provide the same username and password. Login verifies the credentials but does not issue a session token. The calculation routes do not require authentication in this module.

### Run Tests

```bash
docker compose exec -T web python -m pytest tests/unit/ tests/integration/ -v
```

To run just the new Module 12 integration tests:

```bash
docker compose exec -T web python -m pytest tests/integration/test_module12_routes.py -v
```

To stop the containers:

```bash
docker compose down
```

### Docker Hub

Repository: https://hub.docker.com/r/sb2786/601_module9

```bash
docker pull sb2786/601_module9:module12
```

### GitHub Repository

https://github.com/sbouarif/python-web-module9/tree/module12


## Module 13: JWT Login and Registration

This module adds JWT login to the existing user routes and creates simple registration and login pages using HTML, CSS, and JavaScript. No new calculation BREAD features were added for this module.

### Run Locally

Start Docker Desktop, then run:

```bash
docker compose up -d --build
```

Open the registration page at http://localhost:8000/register and the login page at http://localhost:8000/login.

Registration checks the username, email, and password, then stores the new user with a hashed password. Login accepts a username or email, verifies the password, and returns a JWT access token valid for 30 minutes. The browser stores the token for the current tab's session and uses it to request `GET /users/me` with a Bearer authorization header.

### Testing

```bash
docker compose exec -T web python -m pytest tests/unit/ tests/integration/ -v
docker compose exec -T web python -m pytest tests/e2e/ -v
```

The tests cover valid registration and login, an existing user's incorrect password (401), an invalid email address, a short password, successful JWT access to `GET /users/me`, and JWT creation and verification.

### JWT Configuration

The Docker Compose setup uses a development-only JWT secret. For a real deployment, set a private `JWT_SECRET_KEY` environment variable to a long random value. Do not commit production secrets to GitHub.

### Docker Hub

https://hub.docker.com/r/sb2786/601_module9

```bash
docker pull sb2786/601_module9:module13
```

The `module13` tag points to the latest successful deployment. GitHub Actions also publishes a commit-specific tag for every successful push. For example, workflow #34 deployed this exact image tag:

```bash
docker pull sb2786/601_module9:6e447b51901dda98b64147d5e010b23c2dfcf280
```

Workflow #34: https://github.com/sbouarif/python-web-module9/actions/runs/46701802254

For the final submission, use the latest successful Module 13 workflow and its commit SHA to identify the corresponding Docker Hub image.

### GitHub

https://github.com/sbouarif/python-web-module9/tree/module13


## Module 14: User-Specific Calculation BREAD

Module 14 adds a calculation page for browsing, reading, editing, adding, and deleting saved calculations. All calculation API routes require a JWT and only return records that belong to the logged-in user.

### Run the Application

Start Docker Desktop and run:

```bash
docker compose up -d --build
```

Open http://localhost:8000/register to create an account, then log in at http://localhost:8000/login. Open http://localhost:8000/calculations-page to manage your calculations.

The calculation form checks numeric inputs and prevents division by zero. The server also validates these values through Pydantic.

### Database

The Calculation model now stores a `user_id` linked to the User table. Startup checks the existing calculations table and adds this column if it is missing. Earlier calculation rows remain in the database without an assigned user; they are not displayed in user-specific history. New calculations are assigned to the logged-in user.

### Additional Feature: Calculation Summary

The calculation page shows a summary with the total number of saved calculations and counts for each operation. The data comes from `GET /calculations/summary` and only includes the current user's records.

### Run Tests

```bash
docker compose exec -T web python -m pytest tests/unit/ tests/integration/ -v
docker compose exec -T web python -m pytest tests/e2e/ -v
```

Focused Module 14 tests:

```bash
docker compose exec -T web python -m pytest tests/unit/test_summary.py tests/integration/test_module14_routes.py -v
docker compose exec -T web python -m pytest tests/e2e/test_module14.py -v
```

The integration tests verify that users cannot view, update, or delete other users' calculations (404). The E2E tests verify successful BREAD operations, division-by-zero validation, and redirection to login when unauthenticated.

Stop the containers with:

```bash
docker compose down
```

### Docker Hub

Repository: https://hub.docker.com/r/sb2786/601_module9

```bash
docker pull sb2786/601_module9:module14
```

GitHub Actions also publishes a commit-specific image tag, which can be matched to the successful workflow run.

### GitHub Repository

https://github.com/sbouarif/python-web-module9/tree/module14


## Final Project: Power Calculations

The final project builds on Module 14 by adding **Power (exponentiation)** as a fifth operation. Users can calculate a number raised to a power, save it to their own history, edit it, read it, and delete it. The Calculation Summary now also counts Power operations.

### Main Features

- User registration and login with hashed passwords and JWT authentication.
- User-specific calculation history with all five BREAD operations.
- Add, Subtract, Multiply, Divide, and the new Power calculation.
- Calculation Summary showing totals for each operation.
- Pydantic validation and front-end checks for invalid inputs.
- PostgreSQL storage through SQLAlchemy.

For Power, the first number is the base and the second is the exponent. For example, `2` raised to `3` gives `8`. Inputs such as `0` raised to `-1` and negative bases with fractional exponents are rejected. Overflowing results are also rejected.

### Run the Application

Open Docker Desktop, then run:

```bash
docker compose up -d --build
```

Register at http://localhost:8000/register, log in at http://localhost:8000/login, and open http://localhost:8000/calculations-page. Select **Power** from the Operation dropdown to use the new feature.

Use `docker compose down` to stop the containers.

### Run Tests

Run all unit and integration tests:

```bash
docker compose exec -T web python -m pytest tests/unit/ tests/integration/ -v
```

Run all Playwright browser tests:

```bash
docker compose exec -T web python -m pytest tests/e2e/ -v
```

Run the focused final-project tests:

```bash
docker compose exec -T web python -m pytest tests/unit/test_power.py tests/integration/test_final_feature.py -v
docker compose exec -T web python -m pytest tests/e2e/test_final_feature.py -v
```

The unit tests check valid powers, fractional and negative exponents, invalid inputs, and overflow. Integration tests check that Power calculations are saved and updated in PostgreSQL and that invalid calculations are not stored. Playwright tests verify the full Power workflow in the browser, including an invalid-input message.

### Database and Security

Power uses the existing Calculation table and does not require a database schema change or an Alembic migration. Saved records belong to the logged-in user, and the FastAPI calculation routes check JWT authentication and record ownership.

### CI/CD and Docker Hub

GitHub Actions runs the tests with PostgreSQL, scans the Docker image, and pushes the image to Docker Hub if all jobs succeed.

Docker Hub repository: https://hub.docker.com/r/sb2786/601_module9

```bash
docker pull sb2786/601_module9:final-project
```

The workflow also publishes an image tag using the full Git commit SHA. The commit-specific tag matches the code tested in that workflow.

Verified deployment example (GitHub Actions workflow #41, all jobs passed):

```bash
docker pull sb2786/601_module9:caff2514d3de0fc0494e5fd9c2d56c02ab868913
```

Workflow: https://github.com/sbouarif/python-web-module9/actions/runs/49133593160

This identifies the exact application image from workflow #41. Later README-only updates do not change the Power functionality; use the newest successful workflow if submitting a newer commit.

### GitHub Repository

https://github.com/sbouarif/python-web-module9/tree/final-project


### Final Project Reflection

The final project was a revision to the calculator application which we had all previously worked on during the course of the semester. Rather than just developing a completely new application from scratch, I chose to expand functionality to the calculator by implementing an additional feature, exponentiation, and improve the calculator’s appearance to make it more visually appealing. Implementing exponentiation also taught me the importance of input validation, especially when dealing with cases like raising zero to a negative power, raising a negative number to a fractional power, or calculations that produce results too large for the application to handle.

After implementing the Power functionality, I had to update some of my previous tests to reflect Power as a valid operation instead of just an unsupported one. During development of the final project I ran 86 unit and integration tests as well as 13 Playwright tests to ensure that the application functions correctly after adding new functionality (exponents), and this didn’t interfere with existing BREAD operations and user authentication. Overall, I learned a lot about how everything in a web application fits together and enjoyed refining my calculator app, even just tweaking little pieces here and there.
