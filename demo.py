# below code is to check the logging config
from src.logger import logging

logging.debug("This is a debug message.")
logging.info("This is an info message.")
logging.warning("This is a warning message.")
logging.error("This is an error message.")
logging.critical("This is a critical message.")

# --------------------------------------------------------------------------------

# below code is to check the exception config
# from src.logger import logging
# from src.exception import MyException
# import sys

# try:
#      a = 1+'Z'
# except Exception as e:
#      logging.info(e)
#      raise MyException(e, sys) from e

# --------------------------------------------------------------------------------

# from src.pipline.training_pipeline import TrainPipeline

# pipline = TrainPipeline()
# pipline.run_pipeline()


from src.components.email_classifier import EmailClassifier

if __name__ == "__main__":
    # Create an instance of the EmailClassifier class for the email you want to test
    email_classifier = EmailClassifier("zeeshantv1994@gmail.com")

    # Run the classification method and print the result
    category = email_classifier.classify_email()

    if category:
        print(f"Email classified as: {category}")
    else:
        print("No category assigned.")
