# AI Code Review Assistant

An AI-assisted Python Code Review application that helps developers analyze Python code, identify potential issues, check code quality, detect security risks, and review previous analysis results.

## Features

- **User Authentication:** Secure registration and login using JWT authentication.
- **Python Code Analysis:** Analyze Python code for potential errors and issues.
- **Code Quality Check:** Uses Pylint to identify code quality problems.
- **Security Analysis:** Uses Bandit to detect potential security vulnerabilities.
- **Complexity Analysis:** Uses Radon to measure code complexity.
- **AI Code Review:** Generates explanations and suggestions for improving code.
- **Python File Upload:** Upload `.py` files directly for analysis.
- **Review History:** Stores and displays previous code reviews.

## Tech Stack

**Frontend**

- React.js
- Vite
- Tailwind CSS
- Axios

**Backend**

- Python
- Flask
- Flask-JWT-Extended
- Flask-SQLAlchemy

**Database**

- PostgreSQL

**Code Analysis Tools**

- Pylint
- Bandit
- Radon

**AI Integration**

- OpenAI SDK
- Mock AI Mode for demonstration and testing

## Project Structure

```text
Ai_code_review_Assistant/
│
├── backend/
│   ├── app.py
│   ├── routes/
│   ├── services/
│   └── models/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
└── README.md
```

## Requirements

- Python 3
- Node.js and npm
- PostgreSQL
- Visual Studio Code (recommended)

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Ai_code_review_Assistant
```

### 2. Backend Setup

Open a terminal:

```bash
cd backend
```

Create and configure the `.env` file with your database connection details and required secret keys.

Make sure PostgreSQL is running and the database is configured.

Start the Flask backend:

```bash
python app.py
```

Backend URL:

`http://127.0.0.1:5000`

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

`http://localhost:5173`

## How to Use

1. Register a new account or log in.
2. Open the dashboard.
3. Upload a Python `.py` file or enter Python code manually.
4. Click **Analyze Code** to perform static code analysis.
5. Click **AI Code Review** to get review suggestions.
6. Check previous reviews in the Review History section.

## AI Review Mode

The project currently supports Mock AI Mode for demonstration and testing.

To use live AI-powered reviews, configure a valid OpenAI API key with available API credits and disable Mock Mode in the project configuration.

## Security Note

- Never upload your `.env` file to GitHub.
- Do not expose API keys, database passwords, or JWT secrets.
- Use environment variables for sensitive configuration.

## Project Objective

The objective of this project is to simplify Python code review by combining static analysis tools and AI-assisted suggestions in a single application.

---

**Developed by Muskan Soni**
