"""Materialize v1 image regions without duplicating binaries in Git."""
import argparse
import json
from pathlib import Path
from PIL import Image
from evaluate import rows,validate

def export(root,dest):
    records=[r for f in sorted(root.rglob("*.jsonl")) for r in rows(f)]
    if not records or root.resolve() in dest.resolve().parents:
        raise ValueError("Use a non-empty dataset and an output outside it")
    validate(records,root)
    by_id={r["id"]:r for r in records}
    dest.mkdir(parents=True,exist_ok=False)
    with (dest/"regions.jsonl").open("w",encoding="utf8") as out:
        for r in records:
            x,y,w,h=r["bbox_xywh"]
            if r.get("parent_id"):
                parent=by_id[r["parent_id"]]
                a,b,c,d=parent["bbox_xywh"]
                if parent["image"]!=r["image"] or not (a<=x and b<=y and x+w<=a+c and y+h<=b+d):
                    raise ValueError("Outside parent: "+r["id"])
            if not all(s.replace("-","").replace("_","").isalnum() for s in (r["kind"],r["id"])):
                raise ValueError("Invalid path token")
            path=dest/r["kind"]/(r["id"]+".png")
            path.parent.mkdir(exist_ok=True)
            with Image.open(root/r["image"]) as im:
                im.crop((x,y,x+w,y+h)).save(path)
            out.write(json.dumps(dict(r,region_image=path.relative_to(dest).as_posix()),ensure_ascii=False)+"\n")
    print(len(records),"regions exported")
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("destination",type=Path)
    export(Path("data"),parser.parse_args().destination)
