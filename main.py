from fastapi import FastAPI, Request
from fastapi.responses import Response

app = FastAPI()

@app.get("/")
async def root():
    return {"status": "Pegasus AI Agent Running"}

@app.post("/voice")
async def voice(request: Request):
    form = await request.form()
    user_speech = form.get("SpeechResult", "")

    if user_speech:
        reply = (
            "That sounds exciting. Based on what you're sharing, "
            "I believe our strategy team can help you generate more qualified leads. "
            "Let’s secure your 30-minute consultation. What day works best for you?"
        )
    else:
        reply = (
            "Thank you for calling Pegasus Agri-Wealth Advisors. "
            "I'm your virtual growth assistant. "
            "Tell me a little about your business."
        )

    twiml = f"""
    <Response>
        <Gather input="speech" action="/voice" method="POST">
            <Say voice="alice">{reply}</Say>
        </Gather>
    </Response>
    """

    return Response(content=twiml.strip(), media_type="application/xml")