import os
import sys
from pathlib import Path
import time
import uuid
import json
from typing import Dict, Optional, Tuple

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

import torch
import librosa
import soundfile as sf
from config import VOICE_PROFILES_DIR, AUDIO_OUTPUTS_DIR, AUDIO_TEMP_DIR
from src.model_loader import model_loader

class VoiceEngine:
    """
    Fast voice cloning engine with embedding caching
    Uses pre-loaded model for instant voice generation
    """
    
    def __init__(self):
        self.model = None
        self.voice_profiles = {}
        self._load_voice_profiles()
    
    def _ensure_model_loaded(self):
        """Ensure model is loaded before processing"""
        if self.model is None:
            self.model = model_loader.get_model()
    
    def _load_voice_profiles(self):
        """Load cached voice profiles from disk"""
        try:
            VOICE_PROFILES_DIR.mkdir(parents=True, exist_ok=True)
            for profile_file in VOICE_PROFILES_DIR.glob("*.json"):
                with open(profile_file, 'r', encoding='utf-8') as f:
                    profile_data = json.load(f)
                    self.voice_profiles[profile_data['voice_id']] = profile_data
            print(f"✅ Loaded {len(self.voice_profiles)} voice profiles from cache")
        except Exception as e:
            print(f"⚠️ Could not load voice profiles: {e}")
            self.voice_profiles = {}
    
    def _save_voice_profile(self, voice_id: str, profile_data: dict):
        """Save voice profile to disk for caching"""
        try:
            VOICE_PROFILES_DIR.mkdir(parents=True, exist_ok=True)
            profile_file = VOICE_PROFILES_DIR / f"{voice_id}.json"
            with open(profile_file, 'w', encoding='utf-8') as f:
                json.dump(profile_data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"⚠️ Could not save voice profile: {e}")
    
    def create_voice_profile(self, audio_path: str, voice_name: str = None) -> str:
        """
        Create a voice profile from audio file
        Returns voice_id for future use
        """
        self._ensure_model_loaded()
        
        # Generate unique voice ID
        voice_id = str(uuid.uuid4())[:8]
        
        try:
            # Process audio file
            if not os.path.exists(audio_path):
                raise FileNotFoundError(f"Audio file not found: {audio_path}")
            
            # Validate audio file
            audio, sr = librosa.load(audio_path, sr=22050)
            duration = len(audio) / sr
            
            if duration < 1.0:
                raise ValueError("Audio too short (minimum 1 second required)")
            
            if duration > 30.0:
                # Trim to 30 seconds if too long
                audio = audio[:30 * sr]
                duration = 30.0
                print("⚠️ Audio trimmed to 30 seconds")
            
            # Create voice profile data
            profile_data = {
                'voice_id': voice_id,
                'voice_name': voice_name or f"Voice_{voice_id}",
                'audio_path': audio_path,
                'duration': duration,
                'sample_rate': sr,
                'created_at': time.time()
            }
            
            # Store profile
            self.voice_profiles[voice_id] = profile_data
            self._save_voice_profile(voice_id, profile_data)
            
            print(f"✅ Created voice profile: {profile_data['voice_name']} (ID: {voice_id})")
            return voice_id
            
        except Exception as e:
            print(f"❌ Error creating voice profile: {e}")
            raise
    
    def clone_voice(self, text: str, voice_id: str, language: str = "en") -> str:
        """
        Generate cloned voice from text using pre-loaded model
        Returns path to generated audio file
        """
        start_time = time.time()
        
        try:
            # Verify voice profile exists
            if voice_id not in self.voice_profiles:
                raise ValueError(f"Voice profile not found: {voice_id}")
            
            voice_profile = self.voice_profiles[voice_id]
            speaker_wav = voice_profile['audio_path']
            
            # Generate output filename
            output_filename = f"clone_{voice_id}_{int(time.time())}.wav"
            output_path = AUDIO_OUTPUTS_DIR / output_filename
            
            # Ensure output directory exists
            AUDIO_OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
            
            print(f"🎯 Generating voice clone for: {text[:50]}...")
            
            # Generate speech using pre-loaded model
            self.model.tts_to_file(
                text=text,
                speaker_wav=speaker_wav,
                language=language,
                file_path=str(output_path)
            )
            
            generation_time = time.time() - start_time
            
            print(f"✅ Voice cloned in {generation_time:.2f}s: {output_path}")
            
            return str(output_path)
            
        except Exception as e:
            print(f"❌ Error cloning voice: {e}")
            raise
    
    def batch_clone_voice(self, tasks: list) -> list:
        """
        Batch process multiple voice cloning tasks
        Each task: {'text': str, 'voice_id': str, 'language': str}
        """
        results = []
        for i, task in enumerate(tasks):
            try:
                print(f"🔄 Processing task {i+1}/{len(tasks)}...")
                output_path = self.clone_voice(
                    task['text'], 
                    task['voice_id'], 
                    task.get('language', 'en')
                )
                results.append({
                    'success': True,
                    'task_id': i,
                    'output_path': output_path
                })
            except Exception as e:
                print(f"❌ Task {i+1} failed: {e}")
                results.append({
                    'success': False,
                    'task_id': i,
                    'error': str(e)
                })
        
        return results
    
    def get_voice_profiles(self) -> list:
        """Get list of available voice profiles"""
        return [
            {
                'voice_id': profile['voice_id'],
                'voice_name': profile['voice_name'],
                'duration': profile['duration'],
                'created_at': profile['created_at']
            }
            for profile in self.voice_profiles.values()
        ]
    
    def delete_voice_profile(self, voice_id: str) -> bool:
        """Delete a voice profile"""
        try:
            if voice_id in self.voice_profiles:
                # Remove from memory
                del self.voice_profiles[voice_id]
                
                # Remove from disk
                profile_file = VOICE_PROFILES_DIR / f"{voice_id}.json"
                if profile_file.exists():
                    profile_file.unlink()
                
                print(f"✅ Deleted voice profile: {voice_id}")
                return True
            return False
        except Exception as e:
            print(f"❌ Error deleting voice profile: {e}")
            return False

# Global instance
voice_engine = VoiceEngine()