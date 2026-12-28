"""Unsafe code for a test of the CodeQL check. Not for merging, and never run."""

import ssl
import subprocess

import requests
from flask import Flask, request

app = Flask(__name__)


@app.route("/run")
def run_command():
    name = request.args.get("name", "")
    return subprocess.check_output("ls " + name, shell=True)


def fetch(url):
    return requests.get(url, verify=False)


def old_tls_context():
    return ssl.SSLContext(ssl.PROTOCOL_TLSv1)
