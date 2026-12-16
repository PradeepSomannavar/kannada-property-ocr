from pathlib import Path
import argparse, hashlib, json, unicodedata
import regex
from PIL import Image

def require(ok, message):
    if not ok:
        raise ValueError(message)

def rows(path):
    for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
        if line.strip():
            yield json.loads(line)

def validate(records, root):
    seen, groups, pages = set(), {}, {}
    for r in records:
        key = r["id"]
        require(key and key not in seen, f"Duplicate or missing ID {key}")
        seen.add(key)
        split = r["split"]
        require(split in ("train","val","test","pending"), key)
        require(r["source"] in ("synthetic","human_copy","historical"), key)
        require(r["status"] in ("draft","verified","unresolved"), key)
        require(isinstance(r["text"],str), key)
        if split != "pending" or r["status"] == "verified":
            require(r["status"]=="verified" and r["text"].strip() and r.get("reviewer"), f"Unverified {key}")
        path = (root/r["image"]).resolve()
        require(root.resolve() in path.parents, key)
        if path not in pages:
            with Image.open(path) as im:
                pages[path] = (im.size,hashlib.sha256(im.convert("RGB").tobytes()).hexdigest())
        (w,h),digest = pages[path]
        x,y,bw,bh = r["bbox_xywh"]
        require(all(type(v) is int for v in r["bbox_xywh"]) and 0<=x<x+bw<=w and 0<=y<y+bh<=h, f"Invalid box {key}")
        for field in ("document_id","source_text_id","style_id","kind"):
            require(r[field], f"Missing {field} in {key}")
        if split == "pending":
            continue
        for group in [("image",digest)]+[(k,r[k]) for k in ("document_id","source_text_id","style_id")]:
            require(groups.setdefault(group,split)==split, f"Split leakage {group}")

def distance(a,b):
    prev=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        row=[i]
        for j,y in enumerate(b,1):
            row.append(min(prev[j]+1,row[-1]+1,prev[j-1]+(x!=y)))
        prev=row
    return prev[-1]

def normalize(s):
    return " ".join(unicodedata.normalize("NFC",s).split())

def score(refs,preds):
    require(refs and refs.keys()==preds.keys(),"Missing, extra, or empty prediction set")
    pairs=[(normalize(t),normalize(preds[k])) for k,t in refs.items()]
    result={"regions":len(pairs),"exact_pct":100*sum(a==b for a,b in pairs)/len(pairs)}
    for metric,tokenize in [("cer_pct",list),("grapheme_error_pct",lambda s:regex.findall(r"\X",s)),("wer_pct",str.split)]:
        seq=[(tokenize(a),tokenize(b)) for a,b in pairs]
        result[metric]=100*sum(distance(a,b) for a,b in seq)/sum(len(a) for a,b in seq)
    nums=lambda s:regex.findall(r"\d+(?:[.,/-]\d+)*",s)
    numbers=[nums(a)==nums(b) for a,b in pairs if nums(a)]
    result["numeric_regions"]=len(numbers)
    result["numeric_exact_pct"]=100*sum(numbers)/len(numbers) if numbers else None
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("data"))
    p.add_argument("--predictions")
    p.add_argument("--split",choices=["val","test"],default="test")
    args=p.parse_args()
    records=[r for f in sorted(args.root.rglob("*.jsonl")) for r in rows(f)]
    require(records,"No annotation rows")
    validate(records,args.root)
    print(len(records),"regions validated")
    if args.predictions:
        test=[r for r in records if r["split"]==args.split]
        predictions={}
        for r in rows(args.predictions):
            require(r["id"] not in predictions,"Duplicate prediction")
            predictions[r["id"]]=r["prediction"]
        print("overall",score({r["id"]:r["text"] for r in test},predictions))
        for field in ["source","kind"]:
            for value in sorted({r[field] for r in test}):
                ref={r["id"]:r["text"] for r in test if r[field]==value}
                print(field,value,score(ref,{k:predictions[k] for k in ref}))
