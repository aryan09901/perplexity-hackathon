import openai
import logging
from config import Config

logger = logging.getLogger(__name__)

class ContentSynthesizer:
    def __init__(self):
        self.api_key = Config.OPENAI_API_KEY
        self.model = Config.OPENAI_MODEL
        openai.api_key = self.api_key
    
    def create_podcast_script(self, topic, research_data):
        """Synthesize research data into an engaging podcast script"""
        try:
            # Prepare research content
            research_content = self._prepare_research_content(research_data)
            
            prompt = self._create_podcast_prompt(topic, research_content)
            
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": """You are a skilled podcast scriptwriter and educational content creator. 
                        Create engaging, conversational podcast scripts that are informative yet easy to follow.
                        Structure the content with a natural flow: introduction, main points with evidence, 
                        counter-arguments, and conclusion. Make it sound like a professional educational podcast."""
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=2000,
                temperature=0.7
            )
            
            script = response.choices[0].message.content.strip()
            logger.info("Successfully generated podcast script")
            return script
            
        except Exception as e:
            logger.error(f"Error creating podcast script: {str(e)}")
            return None
    
    def _prepare_research_content(self, research_data):
        """Prepare research content for synthesis"""
        content_parts = []
        
        for item in research_data:
            content_parts.append(f"## {item['sub_query']}\n{item['content']}\n")
        
        return "\n".join(content_parts)
    
    def _create_podcast_prompt(self, topic, research_content):
        """Create the prompt for podcast script generation"""
        return f"""
        TOPIC: {topic}
        
        RESEARCH DATA:
        {research_content}
        
        Please create a engaging, well-structured podcast script based on the research above.
        
        REQUIREMENTS:
        1. Start with an engaging introduction that hooks the listener
        2. Present the main arguments and supporting evidence clearly
        3. Address counter-arguments and alternative perspectives fairly
        4. Include specific examples and data points from the research
        5. End with a thoughtful conclusion that summarizes key takeaways
        6. Use conversational language suitable for audio delivery
        7. Keep it between 5-10 minutes when spoken (approx 800-1500 words)
        8. Format with clear speaker directions and natural pauses
        
        Make it educational, balanced, and engaging for a student audience.
        """