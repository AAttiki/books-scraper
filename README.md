# Books Data Pipeline

## Project Goal

This project is a simple ETL pipeline built with Python and Docker.

The pipeline scrapes book data from the website BooksToScrape, transforms the data, and exports it into a CSV file.

---

## Features

- Web scraping with BeautifulSoup
- Data transformation with Pandas
- CSV export
- Logging and monitoring
- Error handling and retry system
- Docker containerization

---

## Prerequisites

Before running the project, make sure you have:

- Docker Desktop
- Docker Compose

> Python is already included inside the Docker container used for the project.

---

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas
- Docker

---

## Project Structure

```bash
APP/
│
├── logs/
│   └── pipeline.log
│
├── books.csv
├── scraper.py
├── transform.py
├── main.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## How to Run the Pipeline

Run the following command inside the project folder:

```bash
docker compose up --build
```

---

## Output Files

The pipeline generates:

- `books.csv` → scraped and transformed dataset
- `logs/pipeline.log` → execution logs and monitoring

---

## Monitoring and Logging

The project includes:

- execution logs
- error handling
- retry system
- monitoring with Docker logs

Logs are visible:
- in `pipeline.log`
- with `docker logs books_pipeline`

---

## Author

Aïche