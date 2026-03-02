from fastapi.responses import Response
from ai.pegasus_agent import generate_response

def handle_call(form):
    user_speech = form.get("SpeechResult", "")
    reply = generate_response(user_speech)
    twiml = f'''
<Response>
    <Say voice="Polly.Joanna">{reply}</Say>
    <Gather input="speech" action="/voice" method="POST">
        <Say voice="Polly.Joanna">Please tell me more about your business.</Say>
    </Gather>
</Response>
'''
    return Response(content=twiml, media_type="application/xml")