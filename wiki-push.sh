#!/usr/bin/env bash
# Schiebt eine lokale Markdown-Datei aus pages/ zurück ins Wiki.
#   ./wiki-push.sh netz__einstellungen        (Dateiname ohne .md, __ = /)
#   ./wiki-push.sh                            (alle Seiten)
set -euo pipefail
cd "$(dirname "$0")"
set -a; . ./wikijs.env; set +a
python3 - "$@" <<'PY'
import json,subprocess,os,sys
URL=os.environ['WIKI_URL']; TOK=os.environ['WIKI_TOKEN']
def gql(q,v=None):
    r=subprocess.run(["curl","-sS","--max-time","40",URL,"-H",f"Authorization: Bearer {TOK}",
      "-H","Content-Type: application/json","--data-binary","@-"],
      input=json.dumps({"query":q,"variables":v or {}}),capture_output=True,text=True)
    return json.loads(r.stdout)
UPDATE="""mutation($id:Int!,$c:String!,$d:String!,$t:String!,$tags:[String]!){
 pages{update(id:$id,content:$c,description:$d,title:$t,tags:$tags,isPublished:true){responseResult{succeeded,message}}}}"""
idx=json.load(open("pages-index.json",encoding='utf-8'))
want=set(sys.argv[1:])
for e in idx:
    key=e["file"].removeprefix("pages/").removesuffix(".md")
    if want and key not in want and e["path"] not in want: continue
    c=open(e["file"],encoding='utf-8').read()
    r=gql(UPDATE,{"id":e["id"],"c":c,"d":e["description"],"t":e["title"],"tags":e["tags"]})
    print(f"/{e['path']:24s}", r["data"]["pages"]["update"]["responseResult"])
PY
