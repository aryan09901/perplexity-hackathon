import os
import tempfile
import logging
from gtts import gTTS
from pydub import AudioSegment
from pydub.effects import normalize
import uuid
from config import Config

logger = logging.getLogger(__name__)

class AudioGenerator:
    def __init__(self):
        self.speech_rate = Config.AUDIO_SPEECH_RATE
        self.volume = Config.AUDIO_VOLUME
    
    def text_to_speech(self, text, topic):
        """Convert text to speech and return the file path"""
        try:
            # Clean the text for TTS
            clean_text = self._clean_text_for_speech(text)
            
            # Generate unique filename
            filename = f"synthscholar_{uuid.uuid4().hex[:8]}.mp3"
            temp_path = os.path.join(tempfile.gettempdir(), filename)
            
            logger.info("Generating speech with gTTS...")
            
            # Create TTS object
            tts = gTTS(
                text=clean_text,
                lang='en',
                slow=False
            )
            
            # Save to temporary file
            tts.save(temp_path)
            
            # Enhance audio quality
            enhanced_path = self._enhance_audio(temp_path)
            
            logger.info(f"Audio generated successfully: {enhanced_path}")
            return enhanced_path
            
        except Exception as e:
            logger.error(f"Error in text_to_speech: {str(e)}")
            return None
    
    def _clean_text_for_speech(self, text):
        """Clean text for better speech synthesis"""
        # Remove markdown markers and special formatting
        clean_text = text.replace('**', '').replace('*', '').replace('#', '')
        clean_text = clean_text.replace('```', '').replace('`', '')
        
        # Ensure proper punctuation for natural pauses
        sentences = clean_text.split('.')
        clean_sentences = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            if sentence and not sentence.endswith(('!', '?', ':')):
                sentence += '.'
            clean_sentences.append(sentence)
        
        return ' '.join(clean_sentences)
    
    def _enhance_audio(self, input_path):
        """Enhance audio quality using pydub"""
        try:
            # Load audio file
            audio = AudioSegment.from_mp3(input_path)
            
            # Normalize volume
            audio = normalize(audio)
            
            # Adjust volume if needed
            if self.volume != 1.0:
                audio = audio + (20 * (self.volume - 1.0))  # Adjust dB
            
            # Save enhanced audio
            audio.export(input_path, format="mp3", bitrate="128k")
            
            return input_path
            
        except Exception as e:
            logger.warning(f"Audio enhancement failed, using original: {str(e)}")
            return input_path