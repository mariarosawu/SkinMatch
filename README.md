# SkinMatch - User Manual

> Personalized skincare recommendations using Content-Based Filtering, One-Hot Encoding & Cosine Similarity.

---

## Table of Contents

1. [System Requirements](#system-requirements)
2. [Project Structure](#project-structure)
3. [Setup: Python API (AI Server)](#setup-python-api-ai-server)
4. [Setup: Laravel App (Web Server)](#setup-laravel-app-web-server)
5. [Running the Application](#running-the-application)
6. [Stopping the Servers](#stopping-the-servers)
7. [Troubleshooting](#troubleshooting)
8. [Pages Overview](#pages-overview)

---

## System Requirements

| Tool        | Version      |
|-------------|--------------|
| PHP         | >= 8.1       |
| Composer    | >= 2.x       |
| Python      | >= 3.10      |
| pip         | >= 23.x      |
| Git         | Any          |

> **Windows users**: You can use [XAMPP](https://www.apachefriends.org/) or [Laragon](https://laragon.org/) to get PHP + Composer easily.

---

## Project Structure

```
skinmatch/
├── laravel-app/        # Laravel 11 web application
│   ├── app/
│   ├── public/
│   ├── resources/views/
│   ├── routes/
│   └── .env.example
│
├── python-api/         # FastAPI AI recommendation server
│   ├── app.py
│   ├── recommendation.py
│   ├── preprocessing.py
│   ├── product_utils.py
│   ├── query_config.py
│   ├── data/           # Place dataset here (datasetskincareta.xlsx)
│   └── requirements.txt
│
├── .gitignore
└── README.md
```

---

## Setup: Python API (AI Server)

### Step 1 — Navigate to the Python API folder

```powershell
cd python-api
```

### Step 2 — Create a virtual environment

```powershell
python -m venv venv
```

### Step 3 — Activate the virtual environment

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

> If you get a PowerShell execution policy error, run:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

### Step 4 — Install dependencies

```powershell
pip install -r requirements.txt
```

### Step 5 — Place the dataset

Place your dataset file (`datasetskincareta.xlsx`) inside:

```
python-api/data/datasetskincareta.xlsx
```

> Create the `data/` folder if it doesn't exist.

---

## Setup: Laravel App (Web Server)

### Step 1 — Navigate to the Laravel folder

```powershell
cd laravel-app
```

### Step 2 — Install PHP dependencies

```powershell
composer install
```

### Step 3 — Set up environment file

```powershell
copy .env.example .env
```

Then open `.env` and configure:

```env
APP_NAME=SkinMatch
APP_URL=http://127.0.0.1:8080

DB_CONNECTION=sqlite
```

### Step 4 — Generate application key

```powershell
php artisan key:generate
```

### Step 5 — Run database migrations (optional)

```powershell
php artisan migrate
```

---

## Running the Application

You need to run **two servers** simultaneously. Open **two separate terminal windows**.

### Terminal 1 — Start the Python AI Server

```powershell
cd python-api
venv\Scripts\Activate.ps1
uvicorn main:app --host 127.0.0.1 --port 8001 --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8001
INFO:     Loading SkinMatch Recommendation Engine
INFO:     Loaded XXX skincare products
INFO:     Building One-Hot Matrix...
INFO:     Recommendation Engine Ready
```

To verify the API is running, open:
```
http://127.0.0.1:8001
```
Expected response: `{"message": "SkinMatch API Running"}`

### Terminal 2 — Start the Laravel Web Server

```powershell
cd laravel-app
php artisan serve --host=127.0.0.1 --port=8080
```

You should see:
```
INFO  Server running on [http://127.0.0.1:8080].
```

### Open the Application

Open your browser and go to:
```
http://127.0.0.1:8080
```

---

## Stopping the Servers

In each terminal, press **`Ctrl + C`** to stop the server.

---

## Troubleshooting

### "AI server is not accessible"
- Make sure the Python API server is running on port `8001`.
- Check that you activated the virtual environment before running uvicorn.
- Verify the dataset file exists at `python-api/data/datasetskincareta.xlsx`.

### "composer install" fails
- Make sure PHP >= 8.1 is installed: `php --version`
- Make sure Composer is installed: `composer --version`

### "pip install" fails
- Make sure Python >= 3.10 is installed: `python --version`
- Try updating pip first: `python -m pip install --upgrade pip`

### PowerShell script execution error
Run this once in PowerShell as Administrator:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Page not found / 404 errors
- Make sure you're visiting `http://127.0.0.1:8080` (not `http://localhost/laravel-app/public`).
- Run `php artisan route:clear` and try again.

---

## Pages Overview

| Page               | URL                          | Description                                           |
|--------------------|------------------------------|-------------------------------------------------------|
| Home               | `/`                          | Landing page with skin type overview and about section |
| Get To Know        | `/get-to-know`               | Education page: skin types and concerns               |
| Recommendation     | `/recommendation`            | Input form: select skin type and concerns             |
| Result             | After form submit            | Product recommendations with match percentage         |

---

## How the AI Works

1. **User input** — skin type and skin concerns are collected from the form.
2. **Query Expansion** — synonyms and associated active ingredients are added.
3. **One-Hot Encoding** — the query and all products are converted to binary (0/1) vectors.
4. **Cosine Similarity** — the query vector is compared to every product vector.
5. **Recommendation** — the highest-scoring product per category (Facewash, Moisturizer, Sunscreen) is returned.
6. **Match Score** — the cosine similarity score is displayed as a percentage.

---

*SkinMatch — Find What Your Skin Truly Needs.*
