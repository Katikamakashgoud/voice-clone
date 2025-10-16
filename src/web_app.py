import os
import sys
from pathlib import Path
import time

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

import gradio as gr
from config import AUDIO_INPUTS_DIR, AUDIO_OUTPUTS_DIR
from src.model_loader import model_loader
from src.voice_engine import voice_engine

class VoiceCloneWebApp:
    """Modern professional voice cloning interface"""
    
    def __init__(self):
        self.model_info = None
        self.setup_complete = False
        
    def setup_application(self):
        """Setup the application and load model"""
        try:
            print("🚀 Starting voice cloning application...")
            
            if model_loader.load_model():
                self.model_info = model_loader.get_model_info()
                self.setup_complete = True
                print("✅ Application setup completed successfully")
                return True
            else:
                print("❌ Failed to load model")
                return False
                
        except Exception as e:
            print(f"❌ Application setup failed: {e}")
            return False
    
    def create_interface(self):
        """Create professional modern interface"""
        
        custom_css = """
        .gradio-container {
            max-width: 1400px !important;
            margin: 0 auto !important;
            font-family: 'Inter', 'Segoe UI', sans-serif !important;
        }
        
        /* Header Styles */
        .header-container {
            background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
            padding: 2rem;
            border-radius: 12px;
            margin-bottom: 2rem;
            color: white;
            text-align: center;
        }
        
        .header-title {
            font-size: 2.5rem !important;
            font-weight: 700 !important;
            margin-bottom: 0.5rem !important;
        }
        
        .header-subtitle {
            font-size: 1.2rem !important;
            opacity: 0.9;
            margin-bottom: 0 !important;
        }
        
        /* Status Panel */
        .status-panel {
            background: white;
            padding: 1.5rem;
            border-radius: 12px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            border: 1px solid #e5e7eb;
            margin-bottom: 1.5rem;
        }
        
        .status-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
            margin-bottom: 1rem;
        }
        
        .status-item {
            display: flex;
            flex-direction: column;
            gap: 0.25rem;
        }
        
        .status-label {
            font-size: 0.875rem;
            color: #6b7280;
            font-weight: 500;
        }
        
        .status-value {
            font-size: 1rem;
            color: #111827;
            font-weight: 600;
        }
        
        /* Card Styles */
        .card {
            background: white;
            padding: 1.5rem;
            border-radius: 12px;
            box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
            border: 1px solid #e5e7eb;
            margin-bottom: 1.5rem;
        }
        
        .card-title {
            font-size: 1.25rem;
            font-weight: 600;
            color: #111827;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        /* Button Styles */
        .btn-primary {
            background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
            color: white !important;
            border: none !important;
            padding: 0.75rem 1.5rem !important;
            border-radius: 8px !important;
            font-weight: 500 !important;
            transition: all 0.2s !important;
        }
        
        .btn-primary:hover {
            transform: translateY(-1px);
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3) !important;
        }
        
        .btn-secondary {
            background: #6b7280 !important;
            color: white !important;
            border: none !important;
            padding: 0.5rem 1rem !important;
            border-radius: 6px !important;
            font-weight: 500 !important;
        }
        
        .btn-danger {
            background: #ef4444 !important;
            color: white !important;
            border: none !important;
            padding: 0.5rem 1rem !important;
            border-radius: 6px !important;
            font-weight: 500 !important;
        }
        
        /* Form Styles */
        .form-group {
            margin-bottom: 1rem;
        }
        
        .form-label {
            display: block;
            font-weight: 500;
            color: #374151;
            margin-bottom: 0.5rem;
        }
        
        /* Tab Styles */
        .tab-nav {
            background: white;
            padding: 1rem;
            border-radius: 12px;
            box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
            margin-bottom: 1.5rem;
        }
        
        /* Voice List */
        .voice-list {
            max-height: 400px;
            overflow-y: auto;
        }
        
        /* Responsive */
        @media (max-width: 768px) {
            .header-title {
                font-size: 2rem !important;
            }
            
            .status-grid {
                grid-template-columns: 1fr;
            }
        }
        """

        with gr.Blocks(
            title="VoiceClone Pro - Instant Voice Cloning",
            theme=gr.themes.Base(primary_hue="indigo", secondary_hue="slate"),
            css=custom_css
        ) as interface:
            
            # Header
            with gr.Column(elem_classes="header-container"):
                gr.Markdown(
                    """
                    <div class="header-title">🎙️ VoiceClone Pro</div>
                    <div class="header-subtitle">Instant Voice Cloning • No Internet Required • Professional Quality</div>
                    """
                )
            
            # System Status
            with gr.Column(elem_classes="status-panel"):
                gr.Markdown("### 📊 System Status")
                with gr.Row():
                    with gr.Column(scale=2):
                        status_grid = f"""
                        <div class="status-grid">
                            <div class="status-item">
                                <span class="status-label">Model Status</span>
                                <span class="status-value" style="color: #10b981;">✅ Ready</span>
                            </div>
                            <div class="status-item">
                                <span class="status-label">Load Time</span>
                                <span class="status-value">{self.model_info['load_time'] if self.model_info else 'N/A'}</span>
                            </div>
                            <div class="status-item">
                                <span class="status-label">Device</span>
                                <span class="status-value">{self.model_info['device'] if self.model_info else 'N/A'}</span>
                            </div>
                            <div class="status-item">
                                <span class="status-label">Voice Profiles</span>
                                <span class="status-value">{len(voice_engine.voice_profiles)}</span>
                            </div>
                        </div>
                        """
                        gr.HTML(status_grid)
                    with gr.Column(scale=1):
                        with gr.Accordion("ℹ️ System Info", open=False):
                            gr.Markdown("""
                            **Model**: XTTS v2  
                            **Generation Time**: 1-3 seconds  
                            **Languages**: 16+ supported  
                            **Audio Format**: WAV (16kHz)
                            """)
            
            # Main Content Tabs
            with gr.Tabs() as tabs:
                
                # Tab 1: Voice Cloning
                with gr.TabItem("🎯 Clone Voice"):
                    with gr.Row():
                        # Left Column - Voice Setup
                        with gr.Column(scale=1):
                            with gr.Column(elem_classes="card"):
                                gr.Markdown("### 1. Voice Setup")
                                
                                # Voice Upload
                                with gr.Group():
                                    gr.Markdown("**Upload Voice Sample**")
                                    voice_file = gr.Audio(
                                        label="",
                                        type="filepath",
                                        sources=["upload"],
                                        show_label=False
                                    )
                                
                                # Voice Name
                                with gr.Group():
                                    voice_name = gr.Textbox(
                                        label="Voice Name",
                                        placeholder="e.g., My Voice, John Doe...",
                                        max_lines=1
                                    )
                                
                                create_profile_btn = gr.Button(
                                    "🎯 Create Voice Profile",
                                    elem_classes="btn-primary",
                                    size="lg"
                                )
                            
                            # Voice Selection
                            with gr.Column(elem_classes="card"):
                                gr.Markdown("### 2. Select Voice")
                                with gr.Row():
                                    voice_profile = gr.Dropdown(
                                        label="Available Profiles",
                                        choices=[p['voice_name'] for p in voice_engine.get_voice_profiles()],
                                        value=None,
                                        interactive=True
                                    )
                                    refresh_voices_btn = gr.Button(
                                        "🔄",
                                        elem_classes="btn-secondary",
                                        size="sm"
                                    )
                        
                        # Right Column - Text Input & Generation
                        with gr.Column(scale=1):
                            with gr.Column(elem_classes="card"):
                                gr.Markdown("### 3. Text & Settings")
                                
                                # Text Input
                                text_input = gr.Textbox(
                                    label="Text to Clone",
                                    placeholder="Enter the text you want the voice to speak...",
                                    lines=4,
                                    max_lines=8,
                                    show_copy_button=True
                                )
                                
                                # Language Selection
                                with gr.Row():
                                    language = gr.Dropdown(
                                        label="Language",
                                        choices=[
                                            ("English", "en"),
                                            ("Spanish", "es"), 
                                            ("French", "fr"),
                                            ("German", "de"),
                                            ("Italian", "it"),
                                            ("Portuguese", "pt"),
                                            ("Japanese", "ja"),
                                            ("Chinese", "zh-cn"),
                                            ("Korean", "ko"),
                                            ("Russian", "ru")
                                        ],
                                        value="en",
                                        scale=2
                                    )
                                
                                # Generate Button
                                generate_btn = gr.Button(
                                    "🚀 Generate Cloned Voice",
                                    elem_classes="btn-primary",
                                    size="lg",
                                    scale=1
                                )
                            
                            # Output Section
                            with gr.Column(elem_classes="card"):
                                gr.Markdown("### 4. Generated Output")
                                output_audio = gr.Audio(
                                    label="Cloned Voice",
                                    type="filepath",
                                    show_download_button=True,
                                    show_share_button=False
                                )
                                output_status = gr.Textbox(
                                    label="Status",
                                    interactive=False,
                                    max_lines=2
                                )
                
                # Tab 2: Batch Processing
                with gr.TabItem("📦 Batch Process"):
                    with gr.Row():
                        with gr.Column(scale=1):
                            with gr.Column(elem_classes="card"):
                                gr.Markdown("### Batch Settings")
                                batch_voice_profile = gr.Dropdown(
                                    label="Voice Profile",
                                    choices=[p['voice_name'] for p in voice_engine.get_voice_profiles()],
                                    value=None
                                )
                                batch_language = gr.Dropdown(
                                    label="Language",
                                    choices=["en", "es", "fr", "de", "it", "pt", "ja", "zh-cn", "ko", "ru"],
                                    value="en"
                                )
                        
                        with gr.Column(scale=2):
                            with gr.Column(elem_classes="card"):
                                gr.Markdown("### Text Input")
                                batch_texts = gr.Textbox(
                                    label="Texts (one per line)",
                                    placeholder="Hello, this is the first text.\nThis is the second text.\nAnd this is the third one...",
                                    lines=10,
                                    show_copy_button=True
                                )
                    
                    with gr.Row():
                        batch_btn = gr.Button(
                            "📦 Process Batch",
                            elem_classes="btn-primary",
                            size="lg"
                        )
                    
                    with gr.Row():
                        batch_status = gr.Textbox(
                            label="Batch Status",
                            interactive=False,
                            max_lines=3
                        )
                
                # Tab 3: Voice Management
                with gr.TabItem("🔧 Manage Voices"):
                    with gr.Row():
                        with gr.Column(scale=2):
                            with gr.Column(elem_classes="card"):
                                gr.Markdown("### Voice Profiles")
                                voice_list = gr.Dataframe(
                                    headers=["Name", "Duration", "Voice ID"],
                                    value=[[p['voice_name'], f"{p['duration']:.1f}s", p['voice_id']] 
                                          for p in voice_engine.get_voice_profiles()],
                                    interactive=False,
                                    datatype=["str", "str", "str"],
                                    row_count=7
                                )
                        
                        with gr.Column(scale=1):
                            with gr.Column(elem_classes="card"):
                                gr.Markdown("### Actions")
                                
                                refresh_list_btn = gr.Button(
                                    "🔄 Refresh List",
                                    elem_classes="btn-secondary",
                                    size="lg"
                                )
                                
                                gr.Markdown("---")
                                
                                delete_voice_id = gr.Textbox(
                                    label="Delete by Voice ID",
                                    placeholder="Enter Voice ID...",
                                    max_lines=1
                                )
                                
                                with gr.Row():
                                    delete_btn = gr.Button(
                                        "🗑️ Delete",
                                        elem_classes="btn-danger"
                                    )
                                
                                gr.Markdown("---")
                                
                                delete_all_btn = gr.Button(
                                    "🗑️ Clear All Voices",
                                    elem_classes="btn-danger",
                                    size="lg"
                                )
                    
                    with gr.Row():
                        management_status = gr.Textbox(
                            label="Action Status",
                            interactive=False,
                            max_lines=2
                        )
            
            # Event Handlers
            create_profile_btn.click(
                fn=self._create_voice_profile,
                inputs=[voice_file, voice_name],
                outputs=[voice_profile, output_status]
            ).then(
                fn=self._refresh_voice_list,
                outputs=[voice_list]
            )
            
            refresh_voices_btn.click(
                fn=self._refresh_voice_profiles,
                outputs=[voice_profile, batch_voice_profile]
            ).then(
                fn=self._refresh_voice_list,
                outputs=[voice_list]
            )
            
            generate_btn.click(
                fn=self._generate_voice,
                inputs=[text_input, voice_profile, language],
                outputs=[output_audio, output_status]
            )
            
            batch_btn.click(
                fn=self._process_batch,
                inputs=[batch_texts, batch_voice_profile, batch_language],
                outputs=[batch_status]
            )
            
            refresh_list_btn.click(
                fn=self._refresh_voice_list,
                outputs=[voice_list]
            ).then(
                fn=self._refresh_voice_profiles,
                outputs=[voice_profile, batch_voice_profile]
            )
            
            delete_btn.click(
                fn=self._delete_voice_profile,
                inputs=[delete_voice_id],
                outputs=[voice_list, management_status]
            ).then(
                fn=self._refresh_voice_profiles,
                outputs=[voice_profile, batch_voice_profile]
            )
            
            delete_all_btn.click(
                fn=self._clear_all_voices,
                outputs=[voice_list, voice_profile, batch_voice_profile, management_status]
            )
            
            # Auto-refresh on load
            interface.load(
                fn=self._refresh_voice_profiles,
                outputs=[voice_profile, batch_voice_profile]
            ).then(
                fn=self._refresh_voice_list,
                outputs=[voice_list]
            )
            
        return interface
    
    # All the helper methods remain the same as previous version
    def _create_voice_profile(self, audio_path, voice_name):
        """Create a new voice profile"""
        try:
            if not audio_path:
                return gr.update(), "❌ Please upload a voice sample first!"
            
            voice_id = voice_engine.create_voice_profile(audio_path, voice_name)
            voice_profiles = voice_engine.get_voice_profiles()
            choices = [p['voice_name'] for p in voice_profiles]
            
            profile_name = voice_name or f"Voice_{voice_id}"
            status = f"✅ Voice profile created: {profile_name} (ID: {voice_id})"
            return gr.update(choices=choices, value=profile_name), status
            
        except Exception as e:
            return gr.update(), f"❌ Error creating voice profile: {str(e)}"
    
    def _refresh_voice_profiles(self):
        """Refresh voice profile dropdowns"""
        voice_profiles = voice_engine.get_voice_profiles()
        choices = [p['voice_name'] for p in voice_profiles]
        return gr.update(choices=choices), gr.update(choices=choices)
    
    def _refresh_voice_list(self):
        """Refresh voice list in management tab"""
        voice_profiles = voice_engine.get_voice_profiles()
        data = [[p['voice_name'], f"{p['duration']:.1f}s", p['voice_id']] 
                for p in voice_profiles]
        return gr.update(value=data)
    
    def _clear_all_voices(self):
        """Clear all voice profiles"""
        try:
            voice_profiles = voice_engine.get_voice_profiles()
            deleted_count = 0
            for profile in voice_profiles:
                if voice_engine.delete_voice_profile(profile['voice_id']):
                    deleted_count += 1
            
            voice_profiles = voice_engine.get_voice_profiles()
            data = [[p['voice_name'], f"{p['duration']:.1f}s", p['voice_id']] 
                    for p in voice_profiles]
            choices = [p['voice_name'] for p in voice_profiles]
            
            return (
                gr.update(value=data),
                gr.update(choices=choices),
                gr.update(choices=choices),
                f"✅ Deleted {deleted_count} voice profiles"
            )
        except Exception as e:
            return gr.update(), gr.update(), gr.update(), f"❌ Error clearing voices: {str(e)}"
    
    def _generate_voice(self, text, voice_name, language):
        """Generate cloned voice"""
        try:
            if not text or not text.strip():
                return None, "❌ Please enter some text to generate!"
            
            if not voice_name:
                return None, "❌ Please select a voice profile first!"
            
            # Find voice ID by name
            voice_profiles = voice_engine.get_voice_profiles()
            voice_id = None
            profile_name = None
            for profile in voice_profiles:
                if profile['voice_name'] == voice_name:
                    voice_id = profile['voice_id']
                    profile_name = profile['voice_name']
                    break
            
            if not voice_id:
                return None, "❌ Voice profile not found! Please refresh and try again."
            
            start_time = time.time()
            output_path = voice_engine.clone_voice(text, voice_id, language)
            generation_time = time.time() - start_time
            
            status = f"✅ Voice generated in {generation_time:.2f}s | Profile: {profile_name}"
            return output_path, status
            
        except Exception as e:
            return None, f"❌ Error generating voice: {str(e)}"
    
    def _process_batch(self, texts, voice_name, language):
        """Process batch of texts"""
        try:
            if not texts or not texts.strip():
                return "❌ Please enter some texts to process!"
            
            if not voice_name:
                return "❌ Please select a voice profile first!"
            
            # Find voice ID by name
            voice_profiles = voice_engine.get_voice_profiles()
            voice_id = None
            for profile in voice_profiles:
                if profile['voice_name'] == voice_name:
                    voice_id = profile['voice_id']
                    break
            
            if not voice_id:
                return "❌ Voice profile not found! Please refresh and try again."
            
            # Prepare tasks
            text_list = [t.strip() for t in texts.split('\n') if t.strip()]
            if not text_list:
                return "❌ No valid texts found. Please enter at least one text line."
            
            tasks = [{'text': text, 'voice_id': voice_id, 'language': language} 
                    for text in text_list]
            
            start_time = time.time()
            results = voice_engine.batch_clone_voice(tasks)
            batch_time = time.time() - start_time
            
            success_count = sum(1 for r in results if r['success'])
            failed_count = len(tasks) - success_count
            
            status = f"✅ Batch completed: {success_count} successful, {failed_count} failed in {batch_time:.2f}s"
            if failed_count > 0:
                status += "\n⚠️ Check console for detailed error messages"
            
            return status
            
        except Exception as e:
            return f"❌ Error processing batch: {str(e)}"
    
    def _delete_voice_profile(self, voice_id):
        """Delete a voice profile"""
        try:
            if not voice_id or not voice_id.strip():
                return self._refresh_voice_list(), "❌ Please enter a Voice ID to delete!"
            
            success = voice_engine.delete_voice_profile(voice_id.strip())
            if success:
                return self._refresh_voice_list(), f"✅ Successfully deleted voice profile: {voice_id}"
            else:
                return self._refresh_voice_list(), f"❌ Voice profile not found: {voice_id}"
                
        except Exception as e:
            return self._refresh_voice_list(), f"❌ Error deleting voice profile: {str(e)}"

def create_app():
    """Create and return the web application"""
    app = VoiceCloneWebApp()
    if app.setup_application():
        return app.create_interface()
    else:
        with gr.Blocks(title="VoiceClone Pro") as error_interface:
            with gr.Column(elem_classes="header-container"):
                gr.Markdown(
                    """
                    <div class="header-title">🎙️ VoiceClone Pro</div>
                    <div class="header-subtitle">System Starting Up...</div>
                    """
                )
            gr.Markdown("Please wait while the application initializes.")
        return error_interface