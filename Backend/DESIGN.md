##############DESIGN NOTE#####################################

# Design Note: FlatZ AI Recommendation Service

## Architecture
- **Data Layer**: CSV/SQLite for demo. PostgreSQL planned for production.
- **Candidate Generation**:
  - Content-based retrieval using text embeddings from service descriptions.
  - Collaborative filtering using interaction history.
  - Popularity & recency retrieval per community/block.
- **Ranking**:
  - Hybrid rule-based model: similarity + recency + popularity + block match.
- **Policy & Safety**:
  - Community isolation: residents only see items relevant to their block.
  - Frequency caps: limit repeated recommendations from the same creator.
  - Low-quality content filtering (down-rank items with very low engagement).
- **APIs**:
  - `/v1/reco/homefeed` – returns ranked feed
  - `/v1/reco/feedback` – logs user actions
  - `/v1/reco/explanations` – optional explainability
- **Scalability**:
  - In real-time production: 
    - Replace CSVs with PostgreSQL
    - Add model training pipeline
    - Deploy as microservice with caching layer
    - Incremental learning for feedback
- **Privacy & Safety**:
  - User IDs anonymized
  - No cross-community data leakage
  - Feedback stored securely

---
