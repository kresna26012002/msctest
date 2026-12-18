from flask import Flask, request, redirect
app = Flask(__name__)

@app.route("/out")
def outbound():
    # vulnerable: unvalidated redirect target (dormant - route registered but endpoint unused by frontend)
    target = request.args.get("to", "https://example.com")
    return redirect(target)
