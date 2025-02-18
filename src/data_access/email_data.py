# file: data_access/email_data.py
from src.configuration.mongo_db_connection import MongoDBClient
from src.logger import logger

class EmailDataFetcher:
    def __init__(self, email: str):
        self.email = email
        self.db_client = MongoDBClient()  # Initialize MongoDB connection
        self.email_collection = self.db_client.database["Emails"]  # Specify collection for email data

    def get_email_data(self):
        try:
            # Fetch the email data based on the email address
            email_data = self.email_collection.find_one({"user_email": self.email})
            if not email_data:
                logger.warning(f"No email found for user: {self.email}")
                return None
            
            # Extract relevant fields (e.g., subject, body, metadata)
            subject = email_data.get("subject", "")
            body = email_data.get("body", "")
            metadata = email_data.get("metadata", {})
            
            # Process the data (you can add any preprocessing here for classification)
            email_content = {
                "subject": subject,
                "body": body,
                "metadata": metadata
            }
            return email_content
        except Exception as e:
            logger.error(f"Error fetching email data: {e}")
            raise e  # Raise error or return None


# Usage
# if __name__ == "__main__":
#     email_data_fetcher = EmailDataFetcher("zeeshantv1994@gmail.com")
#     email_data = email_data_fetcher.get_email_data()
#     if email_data:
#         print(f"Email Data: {email_data}")
        # Proceed to pass the data to the classification model and response generator
