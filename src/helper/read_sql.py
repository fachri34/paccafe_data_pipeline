from dotenv import load_dotenv
import os

load_dotenv(".env")

MODEL_PATH = os.getenv("MODEL_PATH")

def read_sql(file_name):

    file_path = os.path.join(MODEL_PATH, f"{file_name}.sql")

    with open(file_path, "r") as file:
        content = file.read()

    return content