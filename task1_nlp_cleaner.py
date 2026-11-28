import json
import re
from collections import Counter
from pathlib import Path


# Define the project data directory
DATA_DIR = Path(__file__).resolve().parent / "data"


# Common English stop words
STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my", "to",
    "from", "or", "can", "how", "what", "after", "a",
    "an", "in", "of", "for", "it", "are", "was", "were",
    "be", "have", "has", "this", "that", "with", "as",
    "at", "by", "but", "not", "you", "your", "we", "our"
}


# 1. Clean the helpdesk tickets
def clean_tickets(tickets):

    cleaned_tickets = []
    seen_ticket_ids = set()

    for ticket in tickets:

        ticket_id = ticket.get("ticket_id")

        # Remove duplicate tickets
        if ticket_id in seen_ticket_ids:
            continue

        seen_ticket_ids.add(ticket_id)

        query = ticket.get("query")

        # Remove invalid queries
        if not isinstance(query, str):
            continue

        # Remove HTML tags and extra whitespace
        query = re.sub(r"<[^>]*>", "", query)
        query = query.strip()

        if not query:
            continue

        # Create a cleaned ticket record
        cleaned_ticket = {
            "ticket_id": ticket_id,
            "category": ticket.get("category"),
            "query": query,
            "status": ticket.get("status")
        }

        cleaned_tickets.append(cleaned_ticket)

    return cleaned_tickets


# 2. Perform basic NLP preprocessing
def preprocess_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Keep only alphanumeric words
    words = re.findall(r"[a-z0-9]+", text)

    # Remove common English stop words
    filtered_words = [
        word for word in words
        if word not in STOP_WORDS
    ]

    return filtered_words


# 3. Analyze cleaned tickets
def analyze_tickets(cleaned_tickets):

    category_counts = Counter()
    keyword_counts = Counter()

    # Process each cleaned ticket
    for ticket in cleaned_tickets:

        category = ticket.get("category")
        query = ticket.get("query", "")

        # Count tickets by category
        if category:
            category_counts[category] += 1

        # Preprocess the query
        tokens = preprocess_text(query)

        # Store tokens in the ticket record
        ticket["tokens"] = tokens

        # Count keyword frequency
        keyword_counts.update(tokens)

    # Find the five most frequent keywords
    top_keywords = keyword_counts.most_common(5)

    # Save cleaned and tokenized tickets
    output_path = DATA_DIR / "cleaned_tickets.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(cleaned_tickets, file, indent=4)

    # Display summary statistics
    print("\n===== TICKET ANALYSIS =====")

    print("\nValid tickets per category:")
    for category, count in category_counts.items():
        print(f"{category}: {count}")

    print("\nTop 5 most frequent keywords:")
    for keyword, count in top_keywords:
        print(f"{keyword}: {count}")

    print(f"\nTotal valid tickets: {len(cleaned_tickets)}")
    print(f"\nCleaned data saved to: {output_path}")

    return category_counts, top_keywords


# 4. Main function
def main():

    input_path = DATA_DIR / "support_tickets.json"

    # Load the original JSON dataset
    with open(input_path, "r", encoding="utf-8") as file:
        tickets = json.load(file)

    # Clean the tickets
    cleaned_tickets = clean_tickets(tickets)

    # Analyze and save the cleaned tickets
    analyze_tickets(cleaned_tickets)


# Run the program
if __name__ == "__main__":
    main()