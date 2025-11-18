from pathlib import Path
from airflow.models import Variable

BASE_DIR = Path("/opt/airflow")
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"

DATA_URL = Variable.get(
    "DATA_URL",
    default_var="https://s3-geospatial.s3.us-west-2.amazonaws.com/medium_data.csv"
)
PINECONE_API_KEY = Variable.get("PINECONE_API_KEY")
PINECONE_ENV = Variable.get("PINECONE_ENV", default_var="us-east-1")
INDEX_NAME = Variable.get("PINECONE_INDEX_NAME", default_var="semantic-search-fast")

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
EMBED_DIM = 384
