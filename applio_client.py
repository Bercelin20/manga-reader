import pyttsx3
import tempfile


class ApplioClient:
    """Simple local text-to-speech client using pyttsx3.

    This mimics the interface of the ElevenLabs Async client used in the
    project so that narration can be generated locally without calling an
    external API.
    """

    class _TextToSpeech:
        async def convert(self, text: str, voice_id: str | None = None):
            engine = pyttsx3.init()
            # Optionally set voice using voice_id if provided.
            if voice_id is not None:
                for voice in engine.getProperty("voices"):
                    if voice.id == voice_id:
                        engine.setProperty("voice", voice.id)
                        break
            with tempfile.NamedTemporaryFile(suffix=".mp3") as tmp:
                engine.save_to_file(text, tmp.name)
                engine.runAndWait()
                tmp.seek(0)
                audio = tmp.read()
            yield audio

    def __init__(self) -> None:
        self.text_to_speech = self._TextToSpeech()
