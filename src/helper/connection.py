
from sqlalchemy import create_engine
from oauth2client.service_account import ServiceAccountCredentials
import gspread
from dotenv import load_dotenv
import os
import pandas as pd

load_dotenv(".env")

CRED_PATH = os.getenv("CRED_PATH")

def db_connection(user, password, host, port, db):
    engine = create_engine(
        f"postgresql://{user}:{password}@{host}:{port}/{db}"
    )
    
    return engine

def auth_gspread():
   scope = ['https://spreadsheets.google.com/feeds',
             'https://www.googleapis.com/auth/drive']

    #Define your credentials
   credentials = ServiceAccountCredentials.from_json_keyfile_name(CRED_PATH, scope) # Your json file here

   gc = gspread.authorize(credentials)

   return gc

def spreadsheet_connection(key_file):

   gc = auth_gspread()

    #open spreadsheet file by key
   sheet_result = gc.open_by_key(key_file)

   return sheet_result

def extract_sheet(key_file:str, worksheet_name: str) -> pd.DataFrame:
    # init sheet
   sheet_result = spreadsheet_connection(key_file)

    # Access the specified worksheet within the spreadsheet
   worksheet_result = sheet_result.worksheet(worksheet_name)

    # Retrieve all values from the worksheet and create a DataFrame
   df_result = pd.DataFrame(worksheet_result.get_all_values())

    # set first rows as columns
   df_result.columns = df_result.iloc[0]

    # get all the rest of the values
   df_result = df_result[1:].copy()

   return df_result