"""Build an offline review copy of one daily batch. No data is sent anywhere."""
from pathlib import Path
import json,base64,sys
from evaluate import rows
batch=Path('data')/sys.argv[1]
data=list(rows(batch/'annotations.jsonl'))
images={k:'data:image/'+('png' if k.endswith('.png') else 'jpeg')+';base64,'+base64.b64encode((Path('data')/k).read_bytes()).decode() for k in {r['image'] for r in data}}
html="""<!doctype html><meta charset=utf-8><title>Kannada OCR | Review</title>
<style>body{font:16px system-ui;margin:3%;color:#17332f;background:#f4f6f3}header{position:sticky;top:0;background:#f4f6f3;padding:14px 0}article{background:white;padding:18px;margin:10px 0;border:1px solid #bfd4ce}section{display:grid;grid-template-columns:55% auto;gap:18px}canvas{max-width:100%;height:auto}textarea{width:97%;font:20px/1.65 'Nirmala UI',sans-serif}strong{color:#983500}button,select{padding:9px}button{background:#165c52;color:white;border:none}summary{cursor:pointer} @media(max-width:750px){section{display:block}}</style>
<h1>Kannada handwriting review</h1>
Edit the visible reading. Open the prompt only after reading the image. Download edits before closing. All rows stay pending.
<header><select id="filter"><option value="">All regions</option><option>page</option><option>paragraph</option><option>line</option><option>word</option><option>unresolved</option></select> <button id="save">Download draft JSONL</button></header>
<main></main><script>
const data=DATA,images=IMAGES;
let main=document.querySelector('main');
function add(parent,tag,t){let el=document.createElement(tag);el.textContent=t||'';parent.append(el);return el}
for(const r of data){
 let a=add(main,'article');a.dataset.tags=[r.kind,r.status].join(' ');
 add(a,'b',r.id+' · '+r.kind+' · '+r.status);add(a,'strong',' '+r.review_notes.join(' / '));
 let panel=add(a,'section'),c=add(panel,'canvas'),[x,y,w,h]=r.bbox_xywh;c.width=w;c.height=h;
 let im=new Image();im.onload=()=>c.getContext('2d').drawImage(im,x,y,w,h,0,0,w,h);im.src=images[r.image];
 let side=add(panel,'aside'),box=add(side,'textarea');box.lang='kn';box.value=r.candidate_text;box.rows=Math.max(2,r.prompt_text.split('\n').length+1);box.oninput=()=>r.candidate_text=box.value;
 let d=add(side,'details');add(d,'summary','Intended text');add(d,'p',r.prompt_text);
}
document.querySelector('#filter').onchange=e=>{for(let a of main.children)a.hidden=!a.dataset.tags.includes(e.target.value)};
document.querySelector('#save').onclick=()=>{let link=document.createElement('a');link.download='draft-review.jsonl';link.href=URL.createObjectURL(new Blob(data.map(r=>JSON.stringify(r)+String.fromCharCode(10)),{type:'application/jsonl'}));link.click()};
</script>"""
Path(sys.argv[2]).write_text(html.replace('IMAGES',json.dumps(images)).replace('DATA',json.dumps(data).replace('<',r'\u003c')),encoding='utf8')
