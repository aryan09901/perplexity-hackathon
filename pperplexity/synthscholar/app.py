from flask import Flask, render_template, request, jsonify, send_file
import os
import tempfile
import logging
from datetime import datetime
from utils.research_agent import ResearchAgent
from utils.content_synthesizer import ContentSynthesizer
from utils.audio_generator import AudioGenerator
from config import Config

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config.from_object(Config)

# Initialize components
research_agent = ResearchAgent()
content_synthesizer = ContentSynthesizer()
audio_generator = AudioGenerator()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()})

@app.route('/research', methods=['POST'])
def create_research_podcast():
    try:
        data = request.get_json()
        topic = data.get('topic', '').strip()
        
        if not topic:
            return jsonify({"error": "Topic is required"}), 400
        
        logger.info(f"Processing research topic: {topic}")
        
        # Step 1: Research with Comet
        logger.info("Starting research phase...")
        research_data = research_agent.research_topic(topic)
        
        if not research_data:
            return jsonify({"error": "Research failed. Please try again."}), 500
        
        # Step 2: Synthesize content
        logger.info("Synthesizing content...")
        podcast_script = content_synthesizer.create_podcast_script(topic, research_data)
        
        if not podcast_script:
            return jsonify({"error": "Content synthesis failed."}), 500
        
        # Step 3: Generate audio
        logger.info("Generating audio...")
        audio_file_path = audio_generator.text_to_speech(podcast_script, topic)
        
        if not audio_file_path:
            return jsonify({"error": "Audio generation failed."}), 500
        
        # Return success response
        return jsonify({
            "success": True,
            "audio_url": f"/download/{os.path.basename(audio_file_path)}",
            "script_preview": podcast_script[:500] + "..." if len(podcast_script) > 500 else podcast_script,
            "topic": topic
        })
        
    except Exception as e:
        logger.error(f"Error in create_research_podcast: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/download/<filename>')
def download_audio(filename):
    try:
        temp_dir = tempfile.gettempdir()
        file_path = os.path.join(temp_dir, filename)
        
        if os.path.exists(file_path):
            return send_file(
                file_path,
                as_attachment=True,
                download_name=f"synthscholar_{filename}",
                mimetype="audio/mpeg"
            )
        else:
            return jsonify({"error": "File not found"}), 404
    except Exception as e:
        logger.error(f"Error downloading file: {str(e)}")
        return jsonify({"error": "Download failed"}), 500

@app.errorhandler(413)
def too_large(e):
    return jsonify({"error": "File too large"}), 413

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)