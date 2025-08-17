from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd

# -------------------------
# Load Data (using CSVs for now)
# -------------------------
users_df = pd.read_csv("users.csv")
items_df = pd.read_csv("items.csv")
interactions_df = pd.read_csv("interactions.csv")

app = FastAPI(title="Recommendation API")


# -------------------------
# Recommendation Logic
# -------------------------
def get_recommendations(user_id: int, top_n: int = 5):
    # Check if user exists
    if user_id not in users_df["user_id"].values:
        raise HTTPException(status_code=404, detail="User not found")

    # Items already interacted with
    seen_items = interactions_df[interactions_df["user_id"] == user_id]["item_id"].tolist()

    # Avg rating per item (popularity-based)
    avg_scores = (
        interactions_df.groupby("item_id")["rating"]
        .mean()
        .reset_index()
        .rename(columns={"rating": "avg_rating"})
    )

    # Join with items info
    scored_items = pd.merge(avg_scores, items_df, on="item_id", how="inner")

    # Remove already seen items
    scored_items = scored_items[~scored_items["item_id"].isin(seen_items)]

    # Pick top-N
    top_items = scored_items.sort_values(by="avg_rating", ascending=False).head(top_n)

    # Format output
    recs = []
    for _, row in top_items.iterrows():
        recs.append({
            "item_id": int(row["item_id"]),
            "item_name": row["item_name"],
            "category": row["category"],
            "avg_rating": round(row["avg_rating"], 2)
        })

    return {"user_id": user_id, "recommendations": recs}


# -------------------------
# API Endpoints
# -------------------------

@app.get("/recommend/{user_id}")
def recommend(user_id: int, top_n: int = 5):
    return get_recommendations(user_id, top_n)


# -------------------------
# Feedback Endpoint
# -------------------------
class Feedback(BaseModel):
    user_id: int
    item_id: int
    rating: float


@app.post("/feedback")
def log_feedback(feedback: Feedback):
    # Validate user + item exist
    if feedback.user_id not in users_df["user_id"].values:
        raise HTTPException(status_code=404, detail="User not found")
    if feedback.item_id not in items_df["item_id"].values:
        raise HTTPException(status_code=404, detail="Item not found")

    # Append feedback to interactions dataframe
    new_row = {
        "user_id": feedback.user_id,
        "item_id": feedback.item_id,
        "rating": feedback.rating
    }
    global interactions_df
    interactions_df = pd.concat([interactions_df, pd.DataFrame([new_row])], ignore_index=True)

    # (Optional) Save back to CSV so it persists
    interactions_df.to_csv("interactions.csv", index=False)

    return {"message": "Feedback recorded successfully", "data": new_row}
