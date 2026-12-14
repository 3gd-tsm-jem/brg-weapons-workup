#!/usr/bin/env python3
"""Mac-mini side: poll the repo for new 'workup-request' issues and post them to Slack for approval.
Run by launchd every 5 min. Needs: gh CLI logged in, SLACK_BOT_TOKEN, SLACK_CHANNEL in env, REPO=owner/name.
State: seen.json. A run starts only after an approver reacts :white_check_mark: (handled by the bot)."""
import json, os, subprocess, urllib.request
REPO=os.environ["REPO"]; CH=os.environ["SLACK_CHANNEL"]; TOK=os.environ["SLACK_BOT_TOKEN"]
BOT=os.environ.get("BOT_MENTION","<@U0C85EBML8H>")
seen_f=os.path.join(os.path.dirname(__file__),"seen.json")
seen=set(json.load(open(seen_f))) if os.path.exists(seen_f) else set()
out=subprocess.run(["gh","api",f"repos/{REPO}/issues?labels=workup-request&state=open"],capture_output=True,text=True,check=True).stdout
for i in json.loads(out):
    if i["number"] in seen or "pull_request" in i: continue
    text=f"{BOT} New workup request #{i['number']} (needs :white_check_mark: from Jonathan or Ethan before I run it): {i['html_url']}\n>{(i['body'] or '')[:1500]}"
    req=urllib.request.Request("https://slack.com/api/chat.postMessage",json.dumps({"channel":CH,"text":text}).encode(),{"Authorization":"Bearer "+TOK,"Content-Type":"application/json"})
    urllib.request.urlopen(req,timeout=20); seen.add(i["number"])
json.dump(sorted(seen),open(seen_f,"w"))
