from elevenlabs.client import ElevenLabs

client = ElevenLabs(
    api_key="cea50809d4c5c9c93897a62d10ffe06bb0ea2c24f753ac0baa2b5d4ff82baa01"
)

try:
    audio = client.text_to_speech.convert(
        voice_id="pNInz6obpgDQGcFmaJgB",
        text="Hello world"
    )

    print("TTS Working")

except Exception as e:
    print(e)