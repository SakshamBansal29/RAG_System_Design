from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
print(ROOT)
#load_dotenv(ROOT / ".env")  # puts OPENAI_API_KEY into the environment

