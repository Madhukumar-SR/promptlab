TITLE="PromptLab"

from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
from pydantic import BaseModel, Field
import os, hmac
app=FastAPI(title=TITLE,version='2.0')
ROOT=Path(__file__).parent
@app.get('/',include_in_schema=False)
def home():return FileResponse(ROOT/'static/index.html')
@app.get('/health')
def health():return {'status':'ok','version':'2.0'}
app.mount('/static',StaticFiles(directory=ROOT/'static'),name='static')
def require_token(request, name):
    token=os.getenv(name,'')
    if not token or not hmac.compare_digest(token,request.headers.get('X-Access-Token','')):raise HTTPException(403,'Server access token is required.')

from llm import available,ask
@app.get('/api/config')
def config():return {'llm':bool(available() and os.getenv('LLM_ACCESS_TOKEN'))}


from core import score
from typing import Literal
import time
class Case(BaseModel):
    name:str=Field(min_length=1,max_length=100)
    expected:str=Field(min_length=1,max_length=6000)
    output:str=Field(max_length=12000)
    mode:Literal['exact','contains','json']='exact'
class Batch(BaseModel):cases:list[Case]=Field(min_length=1,max_length=30)
class Compare(BaseModel):
    prompt:str=Field(min_length=1,max_length=6000)
    input:str=Field(max_length=6000)
    expected:str=Field(min_length=1,max_length=6000)
    mode:Literal['exact','contains','json']='exact'
@app.post('/api/evaluate')
def evaluate(batch:Batch):
    rows=[dict(name=c.name,expected=c.expected,output=c.output,match=score(c.output,c.expected,c.mode)) for c in batch.cases]
    return {'results':rows,'matches':sum(r['match'] for r in rows),'total':len(rows)}
@app.post('/api/compare')
def compare(data:Compare,request:Request):
    require_token(request,'LLM_ACCESS_TOKEN');t=time.monotonic()
    try:out=ask(data.prompt,data.input)
    except Exception:raise HTTPException(502,'Model request failed.')
    return {'output':out,'match':score(out,data.expected,data.mode),'seconds':round(time.monotonic()-t,2)}
