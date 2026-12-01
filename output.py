import wave
from piper import PiperVoice

voice = PiperVoice.load('C:/Users/JG Tec/Documents/Programacao/MeusProjetos/Personal-Assistant-V2/voice_files/en_GB-alan-medium.onnx')
with wave.open("test.wav","wb") as wav_file:
    voice.synthesize_wav("Nice to see you again, sir. Workshop playlist playing in a few seconds!", wav_file)
