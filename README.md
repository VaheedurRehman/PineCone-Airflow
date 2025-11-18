# Airflow → Pinecone

End-to-end Airflow pipeline: download Medium subset → preprocess → create Pinecone serverless index (384, dotproduct) → embed with all-MiniLM-L6-v2 → upsert → run query.

## Quickstart
```bash
docker compose down
docker compose up -d
```
Open Airflow: http://localhost:8081  (admin/admin)

### Airflow Variables (Admin → Variables)
- `PINECONE_API_KEY` = <your key>
- `PINECONE_ENV` = us-east-1
- `PINECONE_INDEX_NAME` = semantic-search-fast
- `DATA_URL` = https://s3-geospatial.s3.us-west-2.amazonaws.com/medium_data.csv

### DAG
`pinecone_pipeline` runs these tasks:
1) download_data → 2) preprocess → 3) create_index → 4) embed_and_ingest → 5) run_query

Artifacts:
- `data/medium_data.csv`
- `data/medium_data_preprocessed.parquet`
- `reports/pinecone_query_output.json`

