import os
from flask import Flask, request

app = Flask(__name__)

@app.route("/download")
def download():
    base_dir = "/srv/files"
    filename = request.args.get("file", "")
    # serve requested file from storage dir
    return open(base_dir + '/' + filename, "rb").read()
