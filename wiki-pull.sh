#!/usr/bin/env bash
# Holt den aktuellen Wiki-Stand nach pages/ und aktualisiert pages-index.json.
set -euo pipefail
cd "$(dirname "$0")"
set -a; . ./wikijs.env; set +a
python3 - <<'PY'
import json,subprocess,os
URL=os.environ['WIKI_URL']; TOK=os.environ['WIKI_TOKEN']
def gql(q):
    r=subprocess.run(["curl","-sS","--max-time","30",URL,"-H",f"Authorization: Bearer {TOK}",
      "-H","Content-Type: application/json","--data-binary","@-"],
      input=json.dumps({"query":q}),capture_output=True,text=True)
    return json.loads(r.stdout)
idx=[]
for p in sorted(gql("{ pages { list { id path } } }")["data"]["pages"]["list"],key=lambda x:x["path"]):
    d=gql("{ pages { single(id: %d) { content title description tags{tag} } } }"%p["id"])["data"]["pages"]["single"]
    fn="pages/"+p["path"].replace("/","__")+".md"
    open(fn,"w",encoding='utf-8').write(d["content"])
    idx.append({"id":p["id"],"path":p["path"],"title":d["title"],
                "description":d["description"],"tags":[t["tag"] for t in d["tags"]],"file":fn})
json.dump(idx,open("pages-index.json","w",encoding='utf-8'),ensure_ascii=False,indent=2)
print(f"{len(idx)} Seiten geholt")
PY
