import os
from pathlib import Path

project_name = "src"

list_of_files = [
    # Core module files
    f"{project_name}/__init__.py",

    # Components folder for classification and response generation
    f"{project_name}/components/__init__.py",
    f"{project_name}/components/email_classifier.py",  # Logic to classify emails into categories
    f"{project_name}/components/response_generator.py",  # Logic to generate responses

    # Configuration folder for MongoDB and other settings
    f"{project_name}/configuration/__init__.py",
    f"{project_name}/configuration/mongo_db_connection.py",  # MongoDB connection setup
    f"{project_name}/configuration/sentiment_analysis_config.py",  # Configuration for sentiment analysis

    # Data Access for accessing email data
    f"{project_name}/data_access/__init__.py",
    f"{project_name}/data_access/email_data.py",  # Interacting with the email database

    # Constants for common settings, labels, etc.
    f"{project_name}/constants/__init__.py",
    f"{project_name}/constants/email_labels.py",  # Predefined categories (Labels)

    # Entity folder for defining entities related to email classification and response generation
    f"{project_name}/entity/__init__.py",
    f"{project_name}/entity/email_entity.py",  # Email entity class

    # Exception folder for custom error handling
    f"{project_name}/exception/__init__.py",

    # Logger folder for logging activity and errors
    f"{project_name}/logger/__init__.py",

    # Pipeline for orchestrating email classification and response generation
    f"{project_name}/pipeline/__init__.py",
    f"{project_name}/pipeline/email_pipeline.py",  # The main pipeline for processing emails

    # Utils for common helper functions
    f"{project_name}/utils/__init__.py",
    f"{project_name}/utils/email_utils.py",  # Utility functions (e.g., data cleaning, extraction)

    # Main app to execute and demo functionality
    "app.py",  # Main entry point to run the application
    "requirements.txt",  # Python dependencies for the project
    "Dockerfile",  # Docker setup for the application
    ".dockerignore",  # Files to ignore in Docker
    "demo.py",  # Demo script to show how the model works
    "setup.py",  # Project setup script
    "pyproject.toml",  # Project metadata
    "config/model.yaml",  # Model configuration for email classification or response generation
    "config/schema.yaml",  # Schema for email data validation
]

# Create directories and files based on the list
for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    # Create the directory if it does not exist
    if filedir != "":
        os.makedirs(filedir, exist_ok=True)

    # Create an empty file if it doesn't exist or is empty
    if not os.path.exists(filepath) or os.path.getsize(filepath) == 0:
        with open(filepath, "w") as f:
            pass
    else:
        print(f"File already exists: {filepath}")
