from ml.inference.analyze import analyze_audio

score, errors = analyze_audio(
    "ml/data/l2_arctic/ASI/ASI/wav/arctic_a0001.wav"
)

print("Pronunciation score:", score)
print("Detected errors:", errors)
