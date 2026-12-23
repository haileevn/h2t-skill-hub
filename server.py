import os, sys, hmac, base64, html, json
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
sys.path.insert(0, str(Path(__file__).parent/'h2t-orchestrator'/'scripts'))
from hub import inventory, PAGE
ROOT = Path(__file__).resolve().parent

def main():
    password = os.environ.get('H2T_HUB_PASSWORD','')
    username = os.environ.get('H2T_HUB_USER','admin')
    if len(password) < 24 or ':' in username or not username:
        raise SystemExit('Set H2T_HUB_PASSWORD (at least 24 characters) and a valid username')
    token = ('Basic '+base64.b64encode(f'{username}:{password}'.encode()).decode()).encode()
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def reply(self, status, body, typ='text/plain; charset=utf-8', challenge=False):
            self.send_response(status)
            self.send_header('Content-Type',typ)
            self.send_header('Content-Length',str(len(body)))
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Content-Type-Options','nosniff')
            self.send_header('Referrer-Policy','no-referrer')
            self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
            if challenge: self.send_header('WWW-Authenticate','Basic realm="H2T Skill Hub", charset="UTF-8"')
            self.end_headers(); self.wfile.write(body)
        def do_GET(self):
            if self.path == '/healthz': return self.reply(200,b'ok')
            if not hmac.compare_digest(self.headers.get('Authorization','').encode(),token):
                return self.reply(401,b'Authentication required',challenge=True)
            if self.path not in ('/','/inventory.json'): return self.reply(404,b'Not found')
            rows=inventory([ROOT])
            for r in rows: r['path']=Path(r['path']).name
            if self.path=='/inventory.json': return self.reply(200,json.dumps(rows,ensure_ascii=False).encode(),'application/json')
            esc=lambda x:html.escape(str(x),quote=True)
            trs=''.join(f'<tr data-issue="{str(not r["valid"] or r["duplicate"] or bool(r["symlinks"])).lower()}"><td>{esc(r["name"])}</td><td>{esc(r["path"])}</td><td>{"Can ra soat" if not r["valid"] or r["duplicate"] or r["symlinks"] else "Da dong goi"}</td><td><code>{esc((r["sha256"] or "")[:12])}</code></td></tr>' for r in rows)
            page=PAGE.replace('@@ROWS@@',trs).replace('@@COUNT@@',str(len(rows))).replace('@@ISSUES@@',str(sum(not r['valid'] or r['duplicate'] or bool(r['symlinks']) for r in rows))).replace('Local · v2.0','Server · v2.0.1').replace('Kiểm kê trực tiếp trên máy. Không thay đổi cấu hình.','Kho skill đóng gói trên máy chủ. Không truy cập skill trên máy Mac.')
            self.reply(200,page.encode(),'text/html; charset=utf-8')
    ThreadingHTTPServer(('0.0.0.0',int(os.getenv('PORT','8080'))),Handler).serve_forever()
if __name__=='__main__': main()
