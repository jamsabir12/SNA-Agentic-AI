import json
import logging
from flask import Flask, render_template, request
from agent import run_agent
from db import save_execution

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # Limit request size
logging.basicConfig(level=logging.INFO)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    user_request = ""

    if request.method == "POST":
        user_request = request.form.get("user_request", "").strip()

        if not user_request:
            error = "Please enter a request."
        elif len(user_request) > 1000:
            error = "Request is too long (maximum 1000 characters)."
        else:
            try:
                result = run_agent(user_request)
                save_execution(
                    user_request,
                    result["tool_used"],
                    result["result"]
                )
            except Exception:
                app.logger.exception("Agent/database execution failed")
                error = "Execution could not be saved. Check the server logs."

    return render_template(
        "index.html",
        result=json.dumps(result, indent=2),
        error=error,
        user_request=user_request
    )

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    # For assignment demonstration only. Use a production WSGI server for deployment.
    app.run(host="0.0.0.0", port=5000, debug=False)
