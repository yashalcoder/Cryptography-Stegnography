# stego/audio_stego.py
import wave
import numpy as np

def hide_data_in_audio(input_wav, data_bytes, output_wav):
    data_bits = ''.join(format(byte, '08b') for byte in data_bytes)

    with wave.open(input_wav, 'rb') as wav:
        params = wav.getparams()
        frames = wav.readframes(params.nframes)
        samples = np.frombuffer(frames, dtype=np.int16)

    if len(data_bits) > len(samples):
        raise ValueError("Data too large for audio")

    new_samples = samples.copy()
    for i, bit in enumerate(data_bits):
        new_samples[i] = (new_samples[i] & ~1) | int(bit)

    with wave.open(output_wav, 'wb') as wav_out:
        wav_out.setparams(params)
        wav_out.writeframes(new_samples.tobytes())

def extract_data_from_audio(stego_wav, data_size_bytes):
    total_bits = data_size_bytes * 8
    with wave.open(stego_wav, 'rb') as wav:
        params = wav.getparams()
        frames = wav.readframes(params.nframes)
        samples = np.frombuffer(frames, dtype=np.int16)

    bits = ''
    for i in range(total_bits):
        bits += str(samples[i] & 1)
    bytes_list = [int(bits[i:i+8], 2) for i in range(0, len(bits), 8)]
    return bytes(bytes_list)
