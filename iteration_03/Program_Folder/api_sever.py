from flask import Flask, jsonify, request

app = Flask(__name__)

# Simple in-memory "database"
ITEMS = [
    {"id": 1, "name": "Baseball Bat", "category": "hardware", "price": 29.99},
    {"id": 2, "name": "Soccer Arsenal Jersey", "category": "hardware", "price": 79.00},
    {"id": 3, "name": "Multivariable Notes", "category": "education", "price": 0.00},
    {"id": 4, "name": "Spotify Premium", "category": "media", "price": 3.50},
]

@app.route("/")
def home():
    return "<h1>Welcome to My Flask API Server!</h1><p>Try /api/items or /api/items/2</p>"

# JSON route: return all items
@app.route("/api/items")
def get_items():
    return jsonify({"count": len(ITEMS), "items": ITEMS})

# Route parameter: integer item_id
@app.route("/api/items/<int:item_id>")
def get_item_by_id(item_id: int):
    for item in ITEMS:
        if item["id"] == item_id:
            return jsonify(item)
    return jsonify({"error": f"Item with id {item_id} not found"}), 404

# Query parameter example: /api/search?category=hardware
@app.route("/api/search")
def search_by_category():
    category = request.args.get("category", "").strip().lower()
    if not category:
        return jsonify({"error": "Please provide ?category=..."}), 400
    results = [i for i in ITEMS if i["category"].lower() == category]
    return jsonify({"category": category, "count": len(results), "items": results})

if __name__ == "__main__":
    app.run(debug=True)
