import torch
from ml.utils.audio import load_audio
from ml.models.sincnet import build_sincnet
from ml.models.encoder import BiGRUEncoder

# Load audio
waveform = load_audio("ml/data/l2_arctic/ASI/ASI/wav/arctic_a0001.wav")

# Build models
sincnet = build_sincnet()
encoder = BiGRUEncoder()

# Forward pass
features = sincnet(waveform)
logits = encoder(features)

print("SincNet output shape:", features.shape)
print("Encoder output shape:", logits.shape)
