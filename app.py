from fastapi import FastAPI

calculations = {
        'mean': 'mean',
        'variance': 'var',
        'standard deviation': 'std',
        'max': 'max',
        'min': 'min',
        'sum': 'sum'
    }


app = FastAPI()

@app.get('/')
async def root():
    return {"message": "Hello World"}

@app.get('/operations')
async def current_operation():
    return calculations
