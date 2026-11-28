
import logging
import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"
TIMEOUT = 10

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def clean_post(post):
    """Convert an API post into the required document format."""

    title = post.get("title", "").strip()
    body = " ".join(post.get("body", "").split())

    document = {
        "doc_id": post.get("id"),
        "title": title,
        "content": body,
        "word_count": len(body.split())
    }

    return document


def get_mock_documents():
    """Return sample documents if the API request fails."""

    logging.warning("Using fallback mock documents.")

    return [
        {
            "doc_id": 1,
            "title": "Password Reset Policy",
            "body": "Employees can reset their passwords through the company IT portal.",
            "word_count": 10
        },
        {
            "doc_id": 2,
            "title": "Remote Work Policy",
            "body": "Employees should follow the company's remote work guidelines.",
            "word_count": 8
        }
    ]


def fetch_posts():
    """Fetch posts from the API and convert them into documents."""

    try:
        logging.info("Connecting to the API...")

        response = requests.get(API_URL, timeout=TIMEOUT)
        response.raise_for_status()

        posts = response.json()

        documents = []

        for post in posts[:5]:
            document = clean_post(post)
            documents.append(document)

        logging.info("Successfully fetched %d documents.", len(documents))

        return documents

    except requests.exceptions.Timeout:
        logging.error("The API request timed out.")

    except requests.exceptions.ConnectionError:
        logging.error("Could not connect to the API.")

    except requests.exceptions.HTTPError as error:
        logging.error("The API returned an HTTP error: %s", error)

    except requests.exceptions.RequestException as error:
        logging.error("An API request error occurred: %s", error)

    except ValueError as error:
        logging.error("Could not decode the API response: %s", error)

    return get_mock_documents()


def main():
    documents = fetch_posts()

    print("\n===== API DOCUMENTS =====")

    for document in documents:
        print(document)


if __name__ == "__main__":
    main()
