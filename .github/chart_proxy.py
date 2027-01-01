"""Sits between the chart tool and GitHub's API and adds private-repo language totals.

The totals in private-languages.json are typed in by language only, so no job here
ever holds a token that can see a private repo.
"""
import json
import pathlib
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

PRIVATE = json.loads(pathlib.Path(__file__).with_name("private-languages.json").read_text())


def add_private(reply):
    user = (reply.get("data") or {}).get("user") or {}
    stats = user.get("contributionsCollection")
    if stats:  # later pages carry only repositories
        for name, lang in PRIVATE.items():
            stats["commitContributionsByRepository"].append({
                "repository": {"primaryLanguage": {"name": name, "color": lang["color"]}},
                "contributions": {"totalCount": lang["commits"]},
            })
            stats["totalCommitContributions"] += lang["commits"]
    return reply


class Proxy(BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        request = urllib.request.Request("https://api.github.com/graphql", body, {
            "Authorization": self.headers["Authorization"], "Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=60) as response:
            reply = json.dumps(add_private(json.load(response))).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(reply)))
        self.end_headers()
        self.wfile.write(reply)


if __name__ == "__main__":
    sample = {"data": {"user": {"contributionsCollection": {
        "commitContributionsByRepository": [], "totalCommitContributions": 1}}}}
    total = add_private(sample)["data"]["user"]["contributionsCollection"]["totalCommitContributions"]
    assert total == 1 + sum(lang["commits"] for lang in PRIVATE.values())
    HTTPServer(("127.0.0.1", 8765), Proxy).serve_forever()
