"""SQLite persistence for synthetic operational records and alert configurations."""
import sqlite3
from pathlib import Path
from datetime import date, datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / 'runtime' / 'demo.sqlite3'
STATES = {'Em análise', 'Em execução', 'Aguardando retorno', 'Concluído'}
SEED = [
 ('DEMO-101','Revisar relatório mensal','Operações','Em análise',-2),
 ('DEMO-102','Validar integração de dados','Tecnologia','Em execução',1),
 ('DEMO-103','Conferir documentação','Administrativo','Aguardando retorno',4),
 ('DEMO-104','Atualizar painel de indicadores','Operações','Em execução',7),
 ('DEMO-105','Revisar fluxo de atendimento','Operações','Em análise',0),
 ('DEMO-106','Consolidar indicadores','Tecnologia','Concluído',-1),
 ('DEMO-107','Validar cadastro de teste','Administrativo','Em execução',3),
 ('DEMO-108','Organizar solicitações','Operações','Aguardando retorno',12),
]

def stamp(): return datetime.now(timezone.utc).isoformat(timespec='seconds')

def connect(path=DB):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(path, timeout=10); c.row_factory = sqlite3.Row
    c.execute('PRAGMA foreign_keys=ON')
    c.executescript('''
    CREATE TABLE IF NOT EXISTS tasks(id TEXT PRIMARY KEY, title TEXT NOT NULL, team TEXT NOT NULL, state TEXT NOT NULL, due TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS changes(id INTEGER PRIMARY KEY, task_id TEXT NOT NULL, before TEXT, after TEXT NOT NULL, created TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS runs(id INTEGER PRIMARY KEY, created TEXT NOT NULL, total INTEGER NOT NULL, changed INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS rules(id INTEGER PRIMARY KEY, task_id TEXT NOT NULL REFERENCES tasks(id), days INTEGER NOT NULL CHECK(days BETWEEN 0 AND 30), channel TEXT NOT NULL CHECK(channel IN ('screen','email')), recipient TEXT NOT NULL DEFAULT '', UNIQUE(task_id,days,channel,recipient));
    CREATE TABLE IF NOT EXISTS alerts(id INTEGER PRIMARY KEY, rule_id INTEGER NOT NULL, task_id TEXT NOT NULL, due TEXT NOT NULL, channel TEXT NOT NULL, recipient TEXT NOT NULL, message TEXT NOT NULL, created TEXT NOT NULL, delivery TEXT NOT NULL, UNIQUE(rule_id,due));
    ''')
    return c

def validate(rows):
    if not rows: raise ValueError('Coleta vazia: publicação cancelada.')
    seen=set()
    for r in rows:
        if set(r) != {'id','title','team','state','due'}: raise ValueError('Campos inválidos')
        if not r['id'].startswith('DEMO-') or r['id'] in seen: raise ValueError('Identificador inválido ou duplicado')
        if not r['title'].strip() or not r['team'].strip() or r['state'] not in STATES: raise ValueError('Registro inválido')
        date.fromisoformat(r['due']); seen.add(r['id'])

def publish(c, rows):
    validate(rows)
    changed=0
    with c:
        # The mock source is a complete fixed dataset; do not publish a partial extraction.
        previous={r['id']:r['state'] for r in c.execute('SELECT id,state FROM tasks')}
        if previous and set(previous) != {r['id'] for r in rows}: raise ValueError('Conjunto de registros alterado: publicação cancelada.')
        for r in rows:
            old=previous.get(r['id'])
            if old is not None and old != r['state']:
                c.execute('INSERT INTO changes(task_id,before,after,created) VALUES(?,?,?,?)',(r['id'],old,r['state'],stamp())); changed+=1
            c.execute('INSERT INTO tasks VALUES(:id,:title,:team,:state,:due) ON CONFLICT(id) DO UPDATE SET title=excluded.title,team=excluded.team,state=excluded.state,due=excluded.due',r)
        c.execute('INSERT INTO runs(created,total,changed) VALUES(?,?,?)',(stamp(),len(rows),changed))
    return {'total':len(rows),'changed':changed}

def add_rule(c, task_id, days, channel, recipient=''):
    if type(days) is not int or not 0<=days<=30: raise ValueError('Antecedência deve ser de 0 a 30 dias.')
    if channel not in ('screen','email'): raise ValueError('Canal inválido.')
    recipient=recipient.strip().lower() if channel=='email' else ''
    # Reserved domain only: cannot accidentally send to a real person.
    if channel=='email' and (recipient.count('@')!=1 or not recipient.split('@')[0] or not recipient.endswith('@example.com') or any(x.isspace() for x in recipient)): raise ValueError('Use um e-mail fictício @example.com.')
    with c:
        c.execute('INSERT OR IGNORE INTO rules(task_id,days,channel,recipient) VALUES(?,?,?,?)',(task_id,days,channel,recipient))

def generate_alerts(c, today=None):
    today=today or date.today(); created=0
    with c:
        for r in c.execute('SELECT rules.*,tasks.due,tasks.state,tasks.title FROM rules JOIN tasks ON tasks.id=rules.task_id').fetchall():
            remaining=(date.fromisoformat(r['due'])-today).days
            if r['state']=='Concluído' or remaining>r['days']: continue
            msg=f"{r['task_id']} — {r['title']}: " + (f'vence em {remaining} dia(s)' if remaining>=0 else f'atrasado há {-remaining} dia(s)')
            cur=c.execute('INSERT OR IGNORE INTO alerts(rule_id,task_id,due,channel,recipient,message,created,delivery) VALUES(?,?,?,?,?,?,?,?)',(r['id'],r['task_id'],r['due'],r['channel'],r['recipient'],msg,stamp(),'simulado' if r['channel']=='email' else 'disponível'))
            created+=cur.rowcount
    return created

def snapshot(c):
    tasks=[]
    for r in c.execute('SELECT * FROM tasks ORDER BY due,id'):
        d=dict(r); d['remaining']=(date.fromisoformat(d['due'])-date.today()).days; tasks.append(d)
    return {'tasks':tasks,'rules':[dict(r) for r in c.execute('SELECT * FROM rules ORDER BY id DESC')], 'alerts':[dict(r) for r in c.execute('SELECT * FROM alerts ORDER BY id DESC LIMIT 50')], 'changes':[dict(r) for r in c.execute('SELECT * FROM changes ORDER BY id DESC LIMIT 30')], 'last_run': next((dict(r) for r in c.execute('SELECT * FROM runs ORDER BY id DESC LIMIT 1')),None)}
