"""Local-only HTTP API, dashboard and synthetic BI. Python standard library."""
import argparse, html, json, sqlite3, threading
from datetime import date, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from workflow.store import ROOT, SEED, connect, snapshot, add_rule, generate_alerts

LOCK=threading.Lock()

def mock_bi(scenario):
    rows=[]
    for i,(key,title,team,state,delta) in enumerate(SEED):
        if scenario==1 and i==0: state='Em execução'
        if scenario==2 and i==0: continue
        vals=(key,title,team,state,(date.today()+timedelta(days=delta)).isoformat())
        rows.append('<tr>'+''.join(f'<td>{html.escape(v)}</td>' for v in vals)+'</tr>')
    return '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>BI fictício</title><h1>Fonte BI simulada</h1><p>Registros sintéticos. Não há integração externa.</p><button id="apply" onclick="document.getElementById(\'ready\').hidden=false">Aplicar filtros</button><section id="ready" hidden><table id="records"><thead><tr><th>ID</th><th>Demanda</th><th>Equipe</th><th>Situação</th><th>Prazo</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table></section></html>'

class Handler(BaseHTTPRequestHandler):
    def send_data(self, data, kind='application/json', status=200):
        b=(json.dumps(data,ensure_ascii=False) if kind=='application/json' else data).encode('utf-8')
        self.send_response(status); self.send_header('Content-Type',kind+'; charset=utf-8'); self.send_header('Content-Length',str(len(b))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        p=urlparse(self.path)
        if p.path=='/': return self.send_data((ROOT/'web'/'index.html').read_text(encoding='utf-8'),'text/html')
        if p.path=='/mock-bi':
            s=parse_qs(p.query).get('scenario',['0'])[0]; return self.send_data(mock_bi(int(s) if s in ('0','1','2') else 0),'text/html')
        if p.path=='/api/dashboard':
            c=connect()
            try: return self.send_data(snapshot(c))
            finally: c.close()
        return self.send_data({'error':'Não encontrado'},status=404)
    def do_POST(self):
        # Local demo: reject cross-origin browser writes and non-JSON requests.
        origin=self.headers.get('Origin'); expected=f'http://127.0.0.1:{self.server.server_port}'
        if origin and origin!=expected: return self.send_data({'error':'Origem não permitida'},status=403)
        if self.headers.get_content_type()!='application/json': return self.send_data({'error':'Use JSON'},status=415)
        try:
            length=int(self.headers.get('Content-Length','0'))
            if not 0<length<=8192: raise ValueError('Corpo inválido')
            data=json.loads(self.rfile.read(length))
            if not isinstance(data,dict): raise ValueError('Objeto JSON esperado')
            if self.path=='/api/collect':
                from workflow.collector import run
                with LOCK: result=run(expected+'/mock-bi',data.get('scenario',0))
            elif self.path=='/api/rules':
                c=connect()
                try:
                    add_rule(c,data['task_id'],data['days'],data['channel'],data.get('recipient','')); result={'alerts_created':generate_alerts(c)}
                finally: c.close()
            elif self.path=='/api/alerts/check':
                c=connect()
                try: result={'alerts_created':generate_alerts(c)}
                finally: c.close()
            else: return self.send_data({'error':'Não encontrado'},status=404)
            return self.send_data(result)
        except (ValueError,KeyError,TypeError,AttributeError,sqlite3.IntegrityError) as e: return self.send_data({'error':str(e)},status=400)
        except Exception as e:
            self.log_error('%s',e); return self.send_data({'error':'Falha na execução. Consulte o terminal (verifique a instalação do Chromium).'},status=500)

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--port',type=int,default=8765); args=parser.parse_args()
    server=ThreadingHTTPServer(('127.0.0.1',args.port),Handler)
    print(f'Demo: http://127.0.0.1:{args.port}',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
