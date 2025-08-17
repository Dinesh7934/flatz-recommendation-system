# FlatZ AI Recommendation Service

## Overview
This project implements a **Personalized Recommendation Service** for FlatZ residents.  
It powers a "For You" feed with community-based services and items.  
The backend is built using **FastAPI**, **PostgreSQL/SQLite**, and **Python ML libraries**.

---

## Features
- Data ingestion from `users.csv`, `items.csv`, and `interactions.csv`
- Hybrid recommendation system:
  - Content-based retrieval using text similarity
  - Collaborative filtering
  - Popularity & recency-based retrieval
- Ranking mechanism combining similarity, recency, and popularity
- Policy & Safety Layer:
  - Block/community isolation
  - Creator frequency caps
  - Low-quality content filtering
- FastAPI Endpoints:
  - `GET /v1/reco/homefeed` → Get personalized recommendations
  - `POST /v1/reco/feedback` → Log user feedback
  - `GET /v1/reco/explanations` → (optional) Explanation for recommendations

---

## Requirements
Install dependencies using:

```bash
pip install -r requirements.txt

## For running the serivce
uvicorn main:app --reload

##Endpoints
GET /v1/reco/homefeed?user_id=1

##Sample output 
{
  "user_id": 1,
  "recommendations": [
    {"item_id": 4, "item_name": "Grocery Delivery Service", "category": "Maintenance", "reason": "Popular in your community"},
    {"item_id": 9, "item_name": "House Cleaning Service", "category": "Education", "reason": "Users like you interacted with this"},
    ...
  ]
}

##Feedback
POST /v1/reco/feedback

{
  "user_id": 1,
  "item_id": 4,
  "feedback": "like"
}


{"status": "success", "message": "Feedback recorded"}

