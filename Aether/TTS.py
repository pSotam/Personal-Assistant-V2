import sounddevice as sd
from piper import PiperVoice
import numpy as np

voice = PiperVoice.load('C:/Users/JG Tec/Documents/Programacao/MeusProjetos/Personal-Assistant-V2/voice_files/en_GB-alan-medium.onnx')

def speak(text): #Sempre que precisar usar fala, referencia speak("texto que vai ser falado")
    with sd.OutputStream(samplerate=voice.config.sample_rate, channels=1, dtype='int16') as stream:
        for chunk in voice.synthesize(text):
            audio_array = np.frombuffer(chunk.audio_int16_bytes, dtype=np.int16)
            stream.write(audio_array)

#Test only:
#speak(str(input('O que dizer: ')))
