import os
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).parent
MODELS_DIR = BASE_DIR / "models"
VOICE_PROFILES_DIR = BASE_DIR / "voice_profiles"
AUDIO_DIR = BASE_DIR / "audio"

# Model configuration - USE TTS BUILT-IN CACHING
MODEL_NAME = "tts_models/multilingual/multi-dataset/xtts_v2"

# Audio configuration
AUDIO_INPUTS_DIR = AUDIO_DIR / "inputs"
AUDIO_OUTPUTS_DIR = AUDIO_DIR / "outputs"
AUDIO_TEMP_DIR = AUDIO_DIR / "temp"

# Performance configuration
MAX_VOICE_PROFILES = 100
BATCH_SIZE = 4
GENERATION_TIMEOUT = 30

# Ensure directories exist
def setup_directories():
    directories = [
        MODELS_DIR,
        VOICE_PROFILES_DIR,
        AUDIO_INPUTS_DIR,
        AUDIO_OUTPUTS_DIR,
        AUDIO_TEMP_DIR
    ]
    
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
        print(f"✓ Directory ensured: {directory}")

# Initialize directories on import
setup_directories()