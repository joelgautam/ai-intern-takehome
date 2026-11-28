# AI Intern Take-Home Assignment

## Project Overview

This project is part of an AI Intern take-home assignment. It contains two main tasks: cleaning and analysing support ticket data using Python, and fetching data from an API and converting it into a structured document format.

## Technologies Used

- Python
- Requests
- Regular Expressions (re)
- JSON
- Collections (Counter)

## Project Structure

```text
ai-intern-takehome/
│
├── data/
│   ├── support_tickets.json
│   └── cleaned_tickets.json
│
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── requirements.txt
├── README.md
├── ANSWERS.md
└── .gitignore
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-intern-takehome
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

For macOS and Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## How to Run the Project

### Task 1: Support Ticket Cleaning and NLP

Run:

```bash
python task1_nlp_cleaner.py
```

This script:
- Removes duplicate ticket IDs.
- Removes tickets with missing or empty queries.
- Removes HTML tags and unnecessary whitespace.
- Converts text to lowercase and removes punctuation.
- Tokenizes text and removes common stop words.
- Counts valid tickets by category.
- Displays the five most frequent keywords.
- Saves the cleaned data with tokens to `data/cleaned_tickets.json`.

### Task 2: API Integration

Run:

```bash
python task2_api_client.py
```

This script:
- Sends a GET request to JSONPlaceholder.
- Fetches the first five posts.
- Extracts the post ID, title, and body.
- Cleans unnecessary whitespace.
- Calculates the word count of each post body.
- Handles common API request errors.
- Uses sample fallback documents if the API request fails.

## Assumptions

- The first occurrence of a duplicate ticket ID is kept.
- Tickets with null, empty, or whitespace-only queries are considered invalid.
- HTML tags are removed from ticket queries.
- Common English stop words are removed during text preprocessing.
- The API is expected to return JSON data containing post IDs, titles, and bodies.
- Only the first five API posts are processed.
- If the API request fails, two sample documents are returned as fallback data.

## Challenges and Learnings

One challenge was handling different types of invalid data, such as duplicate records, missing queries, and unnecessary HTML tags.

Another challenge was handling API errors. I used exception handling and logging to make the API script more reliable. I also learned how to structure API responses into a consistent format and calculate word counts.

Through this assignment, I gained practical experience with Python data cleaning, basic NLP, API integration, and error handling.