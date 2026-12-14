#!/usr/bin/env python3
"""Mac-mini side: poll the repo for new 'workup-request' issues and post new ones from TSM analysts to Slack.
Run by launchd every 5 min. Needs: gh CLI logged in, SLACK_BOT_TOKEN, SLACK_CHANNEL in env, REPO=owner/name.
State: seen.json. No per-request approval. Only issues opened by the repo owner, a member or a collaborator are picked up; anyone else's issues are ignored.
Issue text is untrusted: the run wraps it as quoted data in the brief, and results go back as a link in an issue comment, never a push."""
import json, os, subprocess, urllib.request
REPO=os.environ["REPO"]; CH=os.environ["SLACK_CHANNEL"]; TOK=os.environ["SLACK_BOT_TOKEN"]
BOT=os.environ.get("BOT_MENTION","<@U0C85EBML8H>")
seen_f=os.path.join(os.path.dirname(__file__),"seen.json")
seen=set(json.load(open(seen_f))) if os.path.exists(seen_f) else set()
out=subprocess.run(["gh","api",f"repos/{REPO}/issues?labels=workup-request&state=open"],capture_output=True,text=True,check=True).stdout
for i in json.loads(out):
    if i["number"] in seen or "pull_request" in i: continue
    if i.get("author_association") not in ("OWNER","MEMBER","COLLABORATOR"): continue
    text=f"{BOT} New workup request #{i['number']}: {i['html_url']}\n>{(i['body'] or '')[:1500]}"
    req=urllib.request.Request("https://slack.com/api/chat.postMessage",json.dumps({"channel":CH,"text":text}).encode(),{"Authorization":"Bearer "+TOK,"Content-Type":"application/json"})
    urllib.request.urlopen(req,timeout=20); seen.add(i["number"])
json.dump(sorted(seen),open(seen_f,"w"))
