from fastapi import FastAPI
app=FastAPI(title='agents')
@app.get('/api/health')
def h(): return {'status':'ok','node':'agents'}
