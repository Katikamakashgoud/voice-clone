#!/usr/bin/env python3
"""
🎯 Instant Voice Cloning System - Main Application
⚡ Model pre-loaded at startup, instant voice generation forever
"""

import os
import sys
from pathlib import Path
import argparse

# Add src directory to path
sys.path.append(str(Path(__file__).parent / "src"))

from config import setup_directories
from src.web_app import create_app

def check_model_accessible():
    """Verify that the model is accessible through TTS"""
    try:
        from TTS.api import TTS
        print("🔍 Testing model accessibility...")
        tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")
        print("✅ Model is accessible through TTS")
        return True
    except Exception as e:
        print(f"❌ Model accessibility check failed: {e}")
        return False

def main():
    """Main application entry point"""
    print("=" * 60)
    print("🎯 Instant Voice Cloning System")
    print("⚡ Pre-loaded Model • Instant Generation • No Internet Needed")
    print("=" * 60)
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(description="Instant Voice Cloning System")
    parser.add_argument("--host", default="127.0.0.1", help="Host to run server on")
    parser.add_argument("--port", type=int, default=7860, help="Port to run server on")
    parser.add_argument("--share", action="store_true", help="Create public share link")
    
    args = parser.parse_args()
    
    # Setup directories
    print("📁 Setting up directories...")
    setup_directories()
    
    # Verify model accessibility
    print("🔍 Verifying model accessibility...")
    if not check_model_accessible():
        print("\n💡 Run this to fix: python src/setup.py")
        sys.exit(1)
    
    # Create and launch web application
    print("🚀 Launching web application...")
    print(f"🌐 Server: http://{args.host}:{args.port}")
    print("⏳ Loading model (this may take 10-30 seconds)...")
    print("⚡ After loading, voice generation will be INSTANT (1-3 seconds)")
    print("-" * 50)
    
    try:
        app = create_app()
        app.launch(
            server_name=args.host,
            server_port=args.port,
            share=args.share,
            show_error=True,
            show_api=False,
            quiet=True
        )
    except Exception as e:
        print(f"❌ Failed to launch application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()