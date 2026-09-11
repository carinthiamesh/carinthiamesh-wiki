#!/usr/bin/env bash
# Legt eine neue Wiki-Seite an und trägt sie in pages-index.json ein.
#   ./wiki-create.sh <pfad> <datei> <titel> <beschreibung> <tag,tag,tag>
# Beispiel:
#   ./wiki-create.sh meshinfra pages/meshinfra.md "meshinfra" "Aus der IT ..." "netz,betrieb"
# Danach laufen Änderungen wie gewohnt über ./wiki-push.sh meshinfra
set -euo pipefail
cd "$(dirname "$0")"
set -a; . ./wikijs.env; set +a
python3 - "$@" <<'PY'
import json,subprocess,os,sys
URL=os.environ['WIKI_URL']; TOK=os.environ['WIKI_TOKEN']
path,file,title,desc,tags=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5]
tags=[t.strip() for t in tags.split(',') if t.strip()]
def gql(q,v=None):
    r=subprocess.run(["curl","-sS","--max-time","40",URL,"-H",f"Authorization: Bearer {TOK}",
      "-H","Content-Type: application/json","--data-binary","@-"],
      input=json.dumps({"query":q,"variables":v or {}}),capture_output=True,text=True)
    return json.loads(r.stdout)
CREATE="""mutation($c:String!,$d:String!,$p:String!,$t:String!,$tags:[String]!){
 pages{create(content:$c,description:$d,editor:"markdown",isPublished:true,isPrivate:false,
 locale:"de",path:$p,tags:$tags,title:$t){responseResult{succeeded,slug,message},page{id}}}}"""
r=gql(CREATE,{"c":open(file,encoding='utf-8').read(),"d":desc,"p":path,"t":title,"tags":tags})
res=r["data"]["pages"]["create"]
print(res["responseResult"])
if not res["responseResult"]["succeeded"]: sys.exit(1)
pid=res["page"]["id"]
idx=json.load(open("pages-index.json",encoding='utf-8'))
if any(e["path"]==path for e in idx):
    print("schon im Index, nichts eingetragen"); sys.exit(0)
idx.append({"id":pid,"path":path,"title":title,"description":desc,"tags":tags,"file":file})
idx.sort(key=lambda e:e["path"])
json.dump(idx,open("pages-index.json","w",encoding='utf-8'),ensure_ascii=False,indent=2)
print(f"/{path} angelegt, id={pid}, in pages-index.json eingetragen")
PY
