import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    GROQ_API_KEY = os.getenv(GROQ_API_KEY)


if __name__=="__main__":
    print(Config().GROQ_API_KEY)