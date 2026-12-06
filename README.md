
# PrimeCart - E-commerce DevOps and DevSecOps Project

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-Framework-black)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue)
![Git](https://img.shields.io/badge/Git-Version_Control-orange)
![Status](https://img.shields.io/badge/Status-In_Development-green)

## Project Overview

PrimeCart is a Flask-based e-commerce application developed
as an independent learning and portfolio project to demonstrate
practical DevOps and DevSecOps concepts.

The project focuses on application development, version control,
containerization, CI/CD automation, cloud infrastructure,
security scanning, and application monitoring.

## Application Features

- Responsive e-commerce website
- Product listing with images
- Shopping cart management
- Automatic price calculation
- Order placement and confirmation
- Unique order ID generation
- SQLite database integration
- Order history stored in the database
- Environment-based secret management

## Product Catalog

| Product | Price (INR) |
|---------|-------------|
| Laptop | 55,000 |
| Smartphone | 25,000 |
| Headphones | 2,000 |

## Technology Stack

| Component | Technology |
|-----------|------------|
| Frontend | HTML, CSS |
| Backend | Python, Flask |
| Database | SQLite |
| Version Control | Git |
| Configuration | Python dotenv |
| Development Environment | VS Code |
| Operating System | Windows 11 |

## Application Architecture

User Browser
    |
    v
Flask Web Application
    |
    v
Application Business Logic
    |
    v
SQLite Database

## Project Structure

rakuten-ecommerce/
├── static/
│   ├── images/
│   └── style.css
├── templates/
│   ├── index.html
│   └── confirmation.html
├── app.py
├── database.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

## Local Installation

### 1. Create a virtual environment

    python -m venv .venv

### 2. Activate the virtual environment (Windows)

    .\.venv\Scripts\Activate.ps1

### 3. Install dependencies

    pip install -r requirements.txt

### 4. Configure environment variables

Create a .env file using .env.example as a reference.

Generate a secure secret key:

    python -c "import secrets; print(secrets.token_hex(32))"

Configure the following variables:

    SECRET_KEY=your_generated_secret_key
    FLASK_DEBUG=0

### 5. Initialize the database

    python database.py

### 6. Run the application

    python app.py

Open the application in your browser:

http://127.0.0.1:5000/

## Database Design

The application uses three main database tables:

- products: Stores product information.
- orders: Stores order IDs, amounts, and timestamps.
- order_items: Stores individual products within each order.

## Security Practices

- Environment-based secret management
- Removal of hardcoded secret keys
- Sensitive files excluded using .gitignore
- Flask debug mode disabled
- Parameterized SQL queries

## Application Testing

Manual functional testing was performed for:

- Product listing
- Shopping cart functionality
- Price calculation
- Order placement
- Order confirmation
- Database integration
- Responsive website design


## DevOps and DevSecOps Roadmap

- [x] Application development
- [x] Database integration
- [x] Manual functional testing
- [x] Environment-based secret management
- [x] Local Git repository initialization
- [x] GitHub repository integration
- [x] Git branching and merging
- [x] Pull Request workflow
- [ ] Docker containerization
- [ ] CI/CD pipeline automation
- [ ] Kubernetes orchestration
- [ ] Terraform Infrastructure as Code
- [ ] AWS cloud deployment
- [ ] Trivy security scanning
- [ ] Prometheus monitoring
- [ ] Grafana dashboards


## Project Status

Currently under development.

This project is intended for educational purposes and
demonstrates the progressive implementation of DevOps
and DevSecOps practices.

It is an independent portfolio project and is not affiliated
with any commercial e-commerce company.

## Author

Your Name

Aspiring DevOps and DevSecOps Engineer

## Acknowledgements

Developed as a hands-on learning project to gain practical
experience in application development, automation, cloud
computing, and cybersecurity.
