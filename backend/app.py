from flask import Flask, request, jsonify
from retrieval import search_articles
from llm import generate_answer



app = Flask(__name__)


@app.route("/ask", methods=["POST"])
def ask_question():
    data = request.get_json()
    question = data.get("question", "").strip()
    category = data.get("category")  # Optional: "tenancy" or "employment"

    if not question:
        return jsonify({"error": "Please provide a question"}), 400

    # Step 1: Get relevant articles
    results = search_articles(question, category=category, n_results=5)

    if not results["documents"][0]:
        return jsonify({
            "question": question,
            "answer": "I could not find relevant information in the database.",
            "sources": []
        })

    # Step 2: Build context from retrieved articles
    context_parts = []
    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        context_parts.append(f"Article {meta['article']}:\n{doc}")

    context = "\n\n".join(context_parts)


    answer = generate_answer(question, context)

    return jsonify({
        "question": question,
        "answer": answer,
        "sources": results["metadatas"][0]
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
