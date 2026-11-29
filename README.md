# 🏛️ SchemeSaathi — AI Government Scheme Access Platform

<p align="center">

**Discover. Check Eligibility. Get Guidance.**

An AI-powered platform that helps citizens discover relevant government schemes, evaluate eligibility, understand required documents, and access application guidance through a simple web interface.

<p align="center">

[🌐 Live Demo](https://schemesaathi-frontend.onrender.com) • [⚙️ API Documentation](https://schemesaathi-backend-qerf.onrender.com/docs)

</p>

---

## 📌 Overview

**SchemeSaathi** is a full-stack AI-powered government scheme access platform designed to simplify the process of discovering and understanding government welfare schemes.

Citizens often need to search through multiple sources, interpret eligibility requirements, identify required documents, and determine how to apply. SchemeSaathi brings these steps together into a single platform.

The application combines:

* AI-assisted natural-language interaction
* Rule-based eligibility evaluation
* Scheme recommendations
* Government scheme search
* Document requirement lookup
* Step-by-step application guidance
* REST APIs
* PostgreSQL data storage
* A responsive React frontend

---

## ✨ Key Features

### 🤖 AI Government Scheme Assistant

Users can describe their situation in natural language and ask questions about government schemes.

Example:

> "I am a 20 year old female student from Madhya Pradesh with an annual family income of ₹1,00,000. What government schemes am I eligible for?"

The system extracts relevant profile information and evaluates available schemes.

---

### ✅ Eligibility Checker

Check whether a citizen satisfies the eligibility conditions of a specific government scheme.

The system provides:

* Eligibility status
* Matched rules
* Failed rules
* Missing information
* Eligibility score
* Explanation of the result

---

### 🔎 Scheme Search

Search the available government schemes using keywords.

For example:

* student
* women
* agriculture
* pension
* financial assistance

---

### 🎯 Scheme Recommendations

The recommendation system evaluates a citizen profile against available eligibility rules and returns schemes that match the user's profile.

The system considers profile attributes such as:

* Age
* State
* Gender
* Income
* Student status
* Occupation
* Family information
* Landholding status
* Government employment
* Pension information
* Other scheme-specific conditions

---

### 📄 Required Documents

Users can view the documents required for a particular scheme.

Examples include:

* Aadhaar Card
* Residence Certificate
* Student ID
* Other scheme-specific documents

---

### 🧭 Application Guidance

Each supported scheme can provide structured application guidance, including:

1. Where to apply
2. How to begin the application
3. Required documents
4. Form-filling instructions
5. Review and verification
6. Final submission

Where available, the platform also provides the official application portal and source website.

---

## 🏗️ System Architecture

```text
                    ┌─────────────────────────┐
                    │       User / Citizen    │
                    └────────────┬────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │   React + Vite Frontend │
                    │       SchemeSaathi      │
                    └────────────┬────────────┘
                                 │ REST API
                                 ▼
                    ┌─────────────────────────┐
                    │    FastAPI Backend      │
                    │                         │
                    │ • Scheme APIs            │
                    │ • Eligibility Engine     │
                    │ • Recommendation Engine  │
                    │ • AI Assistant            │
                    └────────────┬────────────┘
                                 │
                    ┌────────────┴────────────┐
                    ▼                         ▼
          ┌──────────────────┐      ┌──────────────────┐
          │   PostgreSQL     │      │   AI Service     │
          │    Database      │      │ Natural Language │
          │                  │      │    Processing    │
          └──────────────────┘      └──────────────────┘
```

---

## 🧰 Technology Stack

### Frontend

* React
* Vite
* JavaScript
* HTML5
* CSS3

### Backend

* Python
* FastAPI
* REST API
* Pydantic
* SQLAlchemy

### Database

* PostgreSQL

### AI

* Natural-language profile extraction
* AI-assisted scheme queries
* AI-generated eligibility explanations

### Deployment

* Render Static Site — Frontend
* Render Web Service — Backend
* Render PostgreSQL — Database

---

## 🔌 API Endpoints

The backend exposes REST APIs for the major platform features.

| Method | Endpoint                                    | Purpose                          |
| ------ | ------------------------------------------- | -------------------------------- |
| GET    | `/schemes/`                                 | Retrieve active schemes          |
| GET    | `/schemes/search`                           | Search schemes                   |
| GET    | `/schemes/{scheme_id}`                      | Get scheme details               |
| GET    | `/schemes/{scheme_id}/documents`            | Get required documents           |
| GET    | `/schemes/{scheme_id}/application-guidance` | Get application guidance         |
| POST   | `/eligibility/check/{scheme_id}`            | Check eligibility                |
| POST   | `/eligibility/check-all`                    | Check eligibility across schemes |
| POST   | `/recommendations/`                         | Generate scheme recommendations  |
| POST   | `/ai/ask`                                   | Ask the AI assistant             |

Interactive API documentation:

**Swagger UI:** https://schemesaathi-backend-qerf.onrender.com/docs

---

## 🗄️ Database

The application uses PostgreSQL to store structured government scheme information.

The data model supports:

* Government schemes
* Eligibility rules
* Required documents
* Application guidance
* Scheme metadata
* Eligibility conditions

The backend retrieves and evaluates this structured information through the API layer.

---

## 🚀 Live Demo

### 🌐 Web Application

https://schemesaathi-frontend.onrender.com

### ⚙️ Backend API

https://schemesaathi-backend-qerf.onrender.com

### 📚 API Documentation

https://schemesaathi-backend-qerf.onrender.com/docs

---

## 🖥️ Running Locally

### Prerequisites

Make sure the following are installed:

* Python 3.10+
* Node.js
* npm
* PostgreSQL

---

### 1. Clone the repository

```bash
git clone https://github.com/mohapatranirjhala-stack/government-scheme-ai.git

cd government-scheme-ai
```

---

### 2. Backend setup

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Configure the backend environment variables according to your local setup.

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

### 3. Frontend setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Start the development server:

```bash
npm run dev
```

---

## 🔐 Environment Variables

Do **not** commit API keys, database passwords, or other credentials to GitHub.

Example:

```env
VITE_API_BASE_URL=your_backend_url
```

Keep sensitive backend credentials in environment variables managed by the deployment platform.

---

## 📂 Project Structure

```text
government-scheme-ai/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── ...
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   ├── vite.config.js
│   └── ...
│
├── README.md
└── .gitignore
```

---

## 🧪 Tested Functionality

The deployed application has been tested for:

* [x] Scheme listing
* [x] Scheme search
* [x] Scheme details
* [x] Required documents
* [x] Application guidance
* [x] Individual eligibility checking
* [x] Check-all eligibility
* [x] Scheme recommendations
* [x] AI assistant
* [x] Frontend/backend integration
* [x] PostgreSQL integration
* [x] Production deployment

---

## 🎯 Project Goals

SchemeSaathi was developed to explore how AI and structured eligibility systems can simplify access to public welfare information.

The project focuses on:

* Reducing information-search complexity
* Making eligibility requirements easier to understand
* Providing personalized scheme discovery
* Connecting users with official application resources
* Demonstrating an end-to-end AI-enabled full-stack system

---

## 🔮 Future Improvements

Potential future enhancements include:

* Integration with larger and continuously updated government scheme datasets
* Multilingual and regional-language support
* Voice-based scheme discovery
* More advanced semantic scheme matching
* Automated verification of scheme information
* User accounts and saved schemes
* Application status tracking
* Additional government portals and official data integrations

---

## 👨‍💻 Author

**Nirjhala Mohapatra**

B.Tech — Computer Science and Engineering
VIT Bhopal University

Interested in:

* Software Development
* Artificial Intelligence & Machine Learning
* Full-Stack Development
* Data Structures & Algorithms
* Backend Development

---

## 📄 License

This project is intended for educational and portfolio purposes.

Government scheme information should be verified against the relevant official government portal before making application decisions.

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.
