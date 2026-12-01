import wave
from piper import PiperVoice

voice = PiperVoice.load('C:/Users/JG Tec/Documents/Programacao/MeusProjetos/Personal Assistant V2/voice_files/en_GB-alan-medium.onnx')
with wave.open("test.wav","wb") as wav_file:
    voice.synthesize_wav("Hello, I am called A ether!", wav_file)
