"""Optional scheduled run; requires app.py running locally."""
import argparse, json
from workflow.collector import run
p=argparse.ArgumentParser(); p.add_argument('--port',type=int,default=8765); p.add_argument('--scenario',type=int,choices=[0,1,2],default=0)
a=p.parse_args(); print(json.dumps(run(f'http://127.0.0.1:{a.port}/mock-bi',a.scenario),ensure_ascii=False))
