from ml.utils.audio import load_audio

audio_path = "ml/data/l2_arctic/ASI/ASI/wav/arctic_a0001.wav"  # change if needed

waveform = load_audio(audio_path)

print("Waveform shape:", waveform.shape)
