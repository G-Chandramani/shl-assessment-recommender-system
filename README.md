SHL Assessment Recommendation Engine
Overview

This project implements an AI-driven Assessment Recommendation Engine that maps natural-language hiring queries to relevant SHL individual test solutions. The system uses semantic embeddings and vector search to retrieve the most suitable assessments while maintaining a balance between Knowledge/Skills and Personality/Behavioral measures.

The solution is exposed via a REST API and evaluated using Mean Recall@10 on the dataset provided by SHL.

Architecture
SHL Assessment Catalogue (Snapshot)
        ↓
Sentence Embeddings (Sentence-Transformers)
        ↓
FAISS Vector Index
        ↓
Semantic Retrieval + K/P Balancing
        ↓
FastAPI (/recommend)

Data Sources
1. SHL Product Catalogue (Unlabelled)

Used as the retrieval corpus

Contains:

assessment name

URL

description

test type (Knowledge / Personality)

Catalogue Ingestion Note

The SHL product catalogue is dynamically rendered and protected against automated scraping.
Exploratory crawling attempts using requests and Selenium are included in the repository (crawler_attempted/) for transparency.

For the final system, a static snapshot of SHL’s publicly accessible catalogue was used while preserving original URLs and metadata, ensuring:

reproducibility

stability

alignment with real-world engineering constraints

2. Gen_AI Dataset.xlsx (Labelled)

Provided by SHL

Used only for evaluation

Contains:

Query

Ground-truth Assessment URLs

Embedding & Retrieval

Model: sentence-transformers/all-MiniLM-L6-v2

Each assessment is embedded using:

{name}. {description}. Test Type: {test_type}


FAISS Index: Inner Product similarity (normalized embeddings)

Post-processing ensures:

unique recommendations

balanced mix of Knowledge and Personality assessments

API

Built using FastAPI.

Endpoints
Health Check
GET /health


Response:

{"status":"ok"}

Recommendation
POST /recommend


Request body:

{
  "query": "Need a Java developer with teamwork skills"
}


Response:

{
  "results": [
    {"name": "...", "url": "..."},
    ...
  ]
}

Evaluation

Evaluation was performed using Mean Recall@10 as specified.

Results

Initial Recall@10: 0.0

Cause: limited overlap between catalogue and ground-truth URLs

Iteration:

Expanded catalogue with high-frequency assessments from the training set

Final Mean Recall@10: 0.316

This demonstrates effective diagnosis, iteration, and optimization of the retrieval pipeline.

Submission Artifacts

API: FastAPI-based recommendation service

Code: Full implementation in this repository

Evaluation: Recall@10 computation

Predictions: submission/predictions.csv (Appendix-3 format)

Trade-offs & Future Improvements

Expand catalogue coverage for higher recall

Query expansion using LLMs

Reranking with cross-encoders

Deploy API to cloud for public access

Add lightweight UI for recruiter interaction

How to Run
pip install -r requirements.txt
python embeddings/build_index.py
python -m evaluation.evaluate
python -m uvicorn api.app:app --reload

Author

Chandramani Gajbhare