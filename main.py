from fastapi import FastAPI, Request
from integrations.twilio_webhook import handle_call

app = FastAPI()

@app.post("/voice")
async def voice(request: Request):
    form = await request.form()
    return handle_call(form)