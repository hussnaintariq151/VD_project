from src.data_access.email_data import EmailDataFetcher  # Import the data access layer
from src.logger import logger  # Import your configured logger

class EmailClassifier:
    def __init__(self, email: str):
        self.email = email
        # Initialize the EmailDataFetcher to get email details from the database
        self.fetcher = EmailDataFetcher(email)

    def classify_email(self):
        """
        Fetches the email data and classifies it into a category based on simple rules.
        Returns:
            category (str): The classified category of the email.
        """
        # Fetch email data using the data access layer
        email_data = self.fetcher.get_email_data()
        if not email_data:
            logger.error("No email data found for classification.")
            return None

        # Extract subject and body; convert them to lowercase for consistent matching
        subject = email_data.get("subject", "").lower()
        body = email_data.get("body", "").lower()

        # Simple rule-based classification
        if "urgent" in subject or "urgent" in body:
            category = "Urgent"
        elif "follow up" in body or "continuation" in body:
            category = "Ongoing"
        elif "offer" in subject or "promotion" in subject or "sale" in body:
            category = "Promotions"
        elif "notification" in subject or "alert" in subject:
            category = "Alerts"
        elif "completed" in body or "archived" in body:
            category = "Archived"
        else:
            category = "Updates"

        logger.info(f"Email classified as: {category}")
        return category

if __name__ == "__main__":
    # Example usage: classify an email for a given user
    classifier = EmailClassifier("zeeshantv1994@gmail.com")
    category = classifier.classify_email()
    if category:
        print("Email category:", category)


class EmailClassifier:
    def __init__(self, email):
        self.email = email
        self.email_data_fetcher = EmailDataFetcher(email)

    def classify_email(self):
        try:
            # Fetch email data
            email_data = self.email_data_fetcher.get_email_data()
            if not email_data:
                logger.error(f"No email data found for classification.")
                return None

            logger.info(f"Email data fetched for {self.email}: {email_data}")

            # Implement the classification logic
            if 'urgent' in email_data['subject'].lower():
                return "Urgent"
            elif 'promotion' in email_data['subject'].lower():
                return "Promotion"
            else:
                return "General"

        except Exception as e:
            logger.error(f"Error during classification: {e}")
            return None

