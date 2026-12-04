#!/usr/bin/env python3
"""Tiny cold-outreach runner. build -> outbox.csv; send (dry-run unless --send) with cap, approval gate, suppression, log."""
import argparse, csv, os, re, subprocess, sys, datetime

OPT_OUT = "\n\nIf this isn't relevant, reply STOP and we won't email again."

def build(a):
    rows = list(csv.DictReader(open(a.prospects)))
    out = []
    for r in rows:
        p = os.path.join(a.emails, r["niche"] + ".md")
        if not os.path.exists(p):
            continue
        t = open(p).read()
        subj, body = t.split("\n", 1)
        subj = subj.replace("Subject:", "").strip().format(**r)
        body = body.strip().format(**r) + OPT_OUT
        if re.search(r"\{[a-z_]+\}", subj + body):
            sys.exit("unfilled placeholder for " + r["email"])
        out.append({"email": r["email"].strip().lower(), "subject": subj, "body": body})
    with open("outbox.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["email", "subject", "body"]); w.writeheader(); w.writerows(out)
    print("%d drafts -> outbox.csv" % len(out))
    for o in out[:3]:
        print("---", o["email"], "|", o["subject"])

def send(a):
    if not os.path.exists("approvals.log") or not open("approvals.log").read().strip():
        print("refusing: no approval recorded in approvals.log"); sys.exit(3)
    sup = set(l.strip().lower() for l in open("suppress.txt")) if os.path.exists("suppress.txt") else set()
    sent = set(r["email"] for r in csv.DictReader(open("sent.csv"))) if os.path.exists("sent.csv") else set()
    todo = [r for r in csv.DictReader(open("outbox.csv")) if r["email"] not in sup and r["email"] not in sent][:a.limit]
    if not a.send:
        print("DRY-RUN %d mail(s): %s" % (len(todo), ", ".join(r["email"] for r in todo))); return
    new = not os.path.exists("sent.csv")
    with open("sent.csv", "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["email", "subject", "at"])
        if new: w.writeheader()
        for r in todo:
            here = os.path.dirname(os.path.abspath(__file__))
            relay = os.path.join(here, "..", "..", "apps-script-mail-relay", "code", "mailrelay.py")
            subprocess.run([sys.executable, relay, "send", "--to", r["email"], "--subject", r["subject"], "--body", r["body"]], check=True)
            w.writerow({"email": r["email"], "subject": r["subject"], "at": datetime.datetime.now().isoformat(timespec="seconds")})
    print("sent %d" % len(todo))

ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
b = sub.add_parser("build"); b.add_argument("--prospects", required=True); b.add_argument("--emails", required=True)
s = sub.add_parser("send"); s.add_argument("--limit", type=int, default=10); s.add_argument("--send", action="store_true")
a = ap.parse_args()
build(a) if a.cmd == "build" else send(a)
