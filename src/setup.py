import os
import sys
from pathlib import Path
import time
import shutil

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from config import MODEL_NAME, MODEL_CACHE_DIR

def download_model():
    """Download and cache the XTTS v2 model once during setup"""
    print("🚀 Starting model download setup...")
    print(f"Model: {MODEL_NAME}")
    print(f"Cache directory: {MODEL_CACHE_DIR}")
    
    # Check if model already exists
    if MODEL_CACHE_DIR.exists() and any(MODEL_CACHE_DIR.iterdir()):
        print("✅ Model already exists in cache. Skipping download.")
        return True
    
    print("📥 Downloading XTTS v2 model (this may take 10-30 minutes)...")
    print("File size: ~1.8GB")
    
    try:
        start_time = time.time()
        
        # Import TTS - this will trigger the download
        from TTS.api import TTS
        
        # Initialize TTS - this downloads the model if not present
        print("Initializing TTS model...")
        tts = TTS(MODEL_NAME)
        
        # Get the actual model directory used by TTS
        # The model is automatically cached in the system's cache directory
        # We'll copy it to our local models directory
        
        # Try to find the model files in the system cache
        import os
        possible_cache_locations = [
            os.path.expanduser("~/.local/share/tts"),
            os.path.expanduser("~/.tts"),
            os.path.join(os.path.expanduser("~"), ".cache", "tts")
        ]
        
        model_found = False
        for cache_location in possible_cache_locations:
            if os.path.exists(cache_location):
                # Look for xtts_v2 files
                for root, dirs, files in os.walk(cache_location):
                    if "model_file.pth" in files and "config.json" in files:
                        print(f"📁 Found model files in: {root}")
                        # Copy to our cache directory
                        MODEL_CACHE_DIR.mkdir(parents=True, exist_ok=True)
                        for file in files:
                            src_file = os.path.join(root, file)
                            dst_file = MODEL_CACHE_DIR / file
                            shutil.copy2(src_file, dst_file)
                            print(f"   📄 Copied: {file}")
                        model_found = True
                        break
                if model_found:
                    break
        
        if not model_found:
            print("⚠️ Could not locate downloaded model files automatically")
            print("💡 The model should still work - it's cached by the TTS library")
            # Create a marker file to indicate setup completed
            MODEL_CACHE_DIR.mkdir(parents=True, exist_ok=True)
            with open(MODEL_CACHE_DIR / ".setup_complete", "w") as f:
                f.write("setup_completed")
        
        download_time = time.time() - start_time
        print(f"⏱️ Setup completed in {download_time:.2f} seconds")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during setup: {e}")
        print("💡 This might be a network issue. Please check your connection and try again.")
        return False

def verify_model():
    """Verify that the model is accessible"""
    try:
        from TTS.api import TTS
        print("🔍 Testing model loading...")
        tts = TTS(MODEL_NAME)
        print("✅ Model is accessible and working")
        return True
    except Exception as e:
        print(f"❌ Model verification failed: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("XTTS v2 Model Setup Script")
    print("=" * 60)
    
    success = download_model()
    if success:
        print("\n✅ Verifying model...")
        if verify_model():
            print("\n🎉 Setup completed successfully!")
            print("You can now run: python app.py")
        else:
            print("\n⚠️ Setup completed but model verification failed")
            print("The application might still work. Try running: python app.py")
    else:
        print("\n💥 Setup failed! Please check your internet connection and try again.")
        sys.exit(1)