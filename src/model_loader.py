import os
import sys
from pathlib import Path
import time
import threading

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

import torch
from TTS.api import TTS
from config import MODEL_NAME

class ModelLoader:
    """
    Singleton class for loading and managing the XTTS v2 model
    Uses TTS API directly which handles caching automatically
    """
    
    _instance = None
    _lock = threading.Lock()
    _model_loaded = False
    _model = None
    
    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(ModelLoader, cls).__new__(cls)
            return cls._instance
    
    def __init__(self):
        if not self._model_loaded:
            self._model = None
            self._model_loaded = False
            self._load_time = 0
    
    def load_model(self):
        """Load the model using TTS API - it handles caching automatically"""
        if self._model_loaded and self._model is not None:
            print("✅ Model already loaded, using cached instance")
            return True
        
        print("🔄 Loading XTTS v2 model...")
        print("💡 This may take 10-30 seconds on first run...")
        start_time = time.time()
        
        try:
            # Use TTS API which automatically handles model downloading and caching
            self._model = TTS(MODEL_NAME)
            
            self._model_loaded = True
            self._load_time = time.time() - start_time
            
            # Get device info safely
            device_info = "Unknown"
            try:
                # Try to get device from the model's internal components
                if hasattr(self._model, 'model') and hasattr(self._model.model, 'device'):
                    device_info = str(self._model.model.device)
                elif hasattr(self._model, 'device'):
                    device_info = str(self._model.device)
                else:
                    # Check if we're using GPU by checking torch
                    device_info = "GPU" if torch.cuda.is_available() else "CPU"
            except:
                device_info = "GPU" if torch.cuda.is_available() else "CPU"
            
            print(f"✅ Model loaded successfully in {self._load_time:.2f} seconds")
            print(f"📊 Device: {device_info}")
            print(f"🔊 Model: {MODEL_NAME}")
            
            return True
            
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            self._model_loaded = False
            self._model = None
            return False
    
    def get_model(self):
        """Get the loaded model instance"""
        if not self._model_loaded or self._model is None:
            # Try to load if not loaded
            if not self.load_model():
                raise RuntimeError("Model not loaded and cannot be loaded.")
        return self._model
    
    def is_loaded(self):
        """Check if model is loaded and ready"""
        return self._model_loaded and self._model is not None
    
    def get_load_time(self):
        """Get the initial model load time"""
        return self._load_time
    
    def get_model_info(self):
        """Get model information"""
        if not self.is_loaded():
            return {"status": "Model not loaded"}
        
        # Get device info safely
        device_info = "Unknown"
        try:
            device_info = "GPU" if torch.cuda.is_available() else "CPU"
        except:
            device_info = "Unknown"
        
        return {
            "model_name": MODEL_NAME,
            "load_time": f"{self._load_time:.2f}s",
            "device": device_info,
            "status": "Loaded and ready",
            "cache_location": "System Cache (Automatic)"
        }

# Global instance
model_loader = ModelLoader()