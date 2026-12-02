from piper import PiperVoice
import sounddevice as sd
import numpy as np

tts = PiperVoice.load('C:/Users/JG Tec/Documents/Programacao/MeusProjetos/Personal-Assistant-V2/voice_files/en_GB-alan-medium.onnx')


def falar_em_memoria(texto):
    #Meio que abre o canal de fala e fecha quando terminar de falar
    with sd.OutputStream(samplerate=tts.config.sample_rate, channels=1, dtype='int16') as stream:
    #samplerate=tts.config.sample_rate - Diz a velocidade de reprodução (ex. 22.050 amostras/seg)
    #channels=1 - Áudio sai em mono
    #dtype='int16' - Cada pedacinho do som é representado por um número int de 16 bits
    
        for chunk in tts.synthesize(texto):
            audio_array = np.frombuffer(chunk.audio_int16_bytes, dtype=np.int16)
            stream.write(audio_array)
    
falar_em_memoria(texto="Hey, I am called A  E ther")
