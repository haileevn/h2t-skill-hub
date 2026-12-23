#!/usr/bin/env python3
import argparse, hashlib, html, json, re
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from collections import Counter

def inventory(roots):
    rows=[]
    for root in roots:
        for p in sorted(root.glob('*/SKILL.md')):
            try:
                raw=p.read_text(encoding='utf-8'); front=raw.split('---',2)
                match=re.search(r'^name:\s*["\']?([a-z0-9-]+)["\']?\s*$',front[1],re.M) if raw.startswith('---\n') and len(front)==3 else None
                name=match.group(1) if match else p.parent.name
                h=hashlib.sha256(); links=[]
                for f in sorted(p.parent.resolve().rglob('*')):
                    rel=str(f.relative_to(p.parent.resolve()))
                    if f.is_symlink(): links.append(rel); continue
                    if f.is_file() and '.git' not in f.parts:
                        h.update(rel.encode()+b'\0'+hashlib.sha256(f.read_bytes()).digest())
                rows.append(dict(name=name,path=str(p.parent),sha256=h.hexdigest(),valid=bool(match and re.search(r'^description:',front[1],re.M)),symlinks=links))
            except (OSError,UnicodeError) as e: rows.append(dict(name=p.parent.name,path=str(p.parent),sha256=None,valid=False,symlinks=[],error=type(e).__name__))
    counts=Counter(r['name'] for r in rows)
    for r in rows:r['duplicate']=counts[r['name']]>1
    return rows

def gate(data):
    checks=data['checks']; names=set(); passed=0; blockers=[]
    if not isinstance(checks,list) or not checks: raise ValueError('checks must be nonempty')
    for c in checks:
        n=c['name']; s=c['status']; req=c['required']; evidence=c['evidence']
        if not isinstance(n,str) or not n or n in names or type(req) is not bool or s not in ('pass','fail','skipped','not_applicable') or not isinstance(evidence,str) or not evidence.strip(): raise ValueError('Invalid check')
        names.add(n); passed+=s=='pass'
        if s=='fail' or (req and s!='pass'): blockers.append(n)
    return dict(ready=not blockers and passed>0,passed=passed,total=len(checks),blockers=blockers,notice='Declared evidence only; tests not executed')

def serve(roots,port):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.headers.get('Host') not in (f'127.0.0.1:{port}',f'localhost:{port}'):
                self.send_error(403);return
            if self.path not in ('/','/inventory.json'): self.send_error(404);return
            rows=inventory(roots)
            if self.path=='/inventory.json': body=json.dumps(rows,ensure_ascii=False).encode(); typ='application/json'
            else:
                esc=lambda x:html.escape(str(x),quote=True)
                trs=''.join(f'<tr data-issue="{str(not r["valid"] or r["duplicate"] or bool(r["symlinks"])).lower()}"><td>{esc(r["name"])}</td><td>{esc(r["path"])}</td><td>{"Trung ten" if r["duplicate"] else "Can kiem tra" if not r["valid"] or r["symlinks"] else "Da phat hien"}</td><td><code>{esc((r["sha256"] or "")[:12])}</code></td></tr>' for r in rows)
                body=PAGE.replace('@@ROWS@@',trs).replace('@@COUNT@@',str(len(rows))).replace('@@ISSUES@@',str(sum(not r['valid'] or r['duplicate'] or bool(r['symlinks']) for r in rows))).encode();typ='text/html; charset=utf-8'
            self.send_response(200);self.send_header('Content-Type',typ);self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'; frame-ancestors 'none'");self.end_headers();self.wfile.write(body)
    print(f'http://127.0.0.1:{port}',flush=True); HTTPServer(('127.0.0.1',port),Handler).serve_forever()

PAGE='''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>H2T Skill Hub</title><style> *{box-sizing:border-box}body{margin:0;background:#f3f4f0;color:#252923;font:16px system-ui}header{border-bottom:1px solid #d8ddd3;padding:20px 32px;display:flex;justify-content:space-between;align-items:center}main{max-width:1240px;margin:auto;padding:32px}h1{font-size:32px;font-weight:500;margin:0 0 8px}p{color:#536052}small{color:#536052}.metrics{display:flex;gap:48px;margin:32px 0;padding:24px 0;border-block:1px solid #d8ddd3}.metrics strong{display:block;font:36px ui-monospace,monospace;color:#236345}.tools{display:flex;gap:12px;flex-wrap:wrap;margin:20px 0;align-items:center}input,select,a{font:inherit}input,select{padding:12px;border:1px solid #aab5a9;border-radius:8px;background:white;min-height:44px}a{color:#236345}a:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #236345;outline-offset:3px}.table{overflow:auto;border:1px solid #d8ddd3;border-radius:10px;background:white}table{border-collapse:collapse;width:100%;text-align:left}th,td{padding:16px;border-bottom:1px solid #e5e8e2}th{font-size:14px;font-weight:500;background:#e9ede5}td:nth-child(2){overflow-wrap:anywhere;min-width:200px;color:#536052}code{font-size:13px}tr[data-issue=true] td:nth-child(3){color:#934d14} @media(max-width:600px){main,header{padding:16px}.metrics{gap:24px}h1{font-size:26px}}</style><header><b>H2T / Skill Hub</b><small>Local · v2.0</small></header><main><h1>Kho kỹ năng</h1><p>Kiểm kê trực tiếp trên máy. Không thay đổi cấu hình.</p><div class="metrics"><div><small>Kỹ năng phát hiện</small><strong>@@COUNT@@</strong></div><div><small>Cần rà soát</small><strong>@@ISSUES@@</strong></div></div><div class="tools"><input id="q" aria-label="Tìm kỹ năng" placeholder="Tìm tên hoặc đường dẫn"><select id="f" aria-label="Lọc trạng thái"><option value="all">Tất cả</option><option value="true">Cần rà soát</option></select><a href="/inventory.json" download="h2t-inventory.json">Xuất JSON</a></div><div class="table"><table><thead><tr><th>Tên skill</th><th>Đường dẫn</th><th>Trạng thái</th><th>SHA-256</th></tr></thead><tbody>@@ROWS@@</tbody></table></div><p id="empty" hidden>Không có kỹ năng phù hợp.</p><small>Phương pháp hoàn thiện giao diện tham khảo Unslop — Damir Sokolovsky, CC BY 4.0.</small></main><script>const q=document.getElementById('q'),f=document.getElementById('f');function filter(){let n=0;document.querySelectorAll('tbody tr').forEach(r=>{r.hidden=!(r.textContent.toLowerCase().includes(q.value.toLowerCase())&&(f.value==='all'||r.dataset.issue===f.value));if(!r.hidden)n++});document.getElementById('empty').hidden=n>0}q.addEventListener('input',filter);f.addEventListener('change',filter);filter()</script></html>'''

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',action='append',type=Path); sub=p.add_subparsers(dest='cmd',required=True)
    for n in ('inventory','lock'):sub.add_parser(n)
    for n in ('compare','gate'):sub.add_parser(n).add_argument('file',type=Path)
    sub.add_parser('serve').add_argument('--port',type=int,default=8765)
    a=p.parse_args(); roots=a.root or [Path.home()/'.agents/skills',Path.home()/'.codex/skills']
    if a.cmd=='serve':serve(roots,a.port);return
    if a.cmd=='gate': result=gate(json.loads(a.file.read_text()))
    elif a.cmd=='compare':
        old={r['path']:r for r in json.loads(a.file.read_text())};new={r['path']:r for r in inventory(roots)};result=dict(added=sorted(new.keys()-old.keys()),removed=sorted(old.keys()-new.keys()),changed=sorted(k for k in old.keys()&new.keys() if old[k]!=new[k]))
    else:result=inventory(roots)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if a.cmd=='gate' and not result['ready']:raise SystemExit(1)
if __name__=='__main__':main()
