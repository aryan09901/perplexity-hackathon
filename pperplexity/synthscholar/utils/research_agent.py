import os
import requests
import json
import logging
from config import Config

logger = logging.getLogger(__name__)

class ResearchAgent:
    def __init__(self):
        self.api_key = Config.PERPLEXITY_API_KEY
        self.model = Config.PERPLEXITY_MODEL
        self.base_url = "https://api.perplexity.ai/chat/completions"
        
    def research_topic(self, topic):
        """Use Comet to research the topic and gather comprehensive information"""
        try:
            # Generate sub-queries for comprehensive research
            sub_queries = self._generate_sub_queries(topic)
            research_data = []
            
            for i, query in enumerate(sub_queries):
                logger.info(f"Researching sub-query {i+1}/{len(sub_queries)}: {query}")
                
                response = self._query_comet(query)
                if response:
                    research_data.append({
                        "sub_query": query,
                        "content": response
                    })
            
            return research_data
            
        except Exception as e:
            logger.error(f"Error in research_topic: {str(e)}")
            return None
    
    def _generate_sub_queries(self, topic):
        """Generate sub-queries for comprehensive research"""
        sub_queries = [
            f"What are the main benefits and advantages of {topic}?",
            f"What are the criticisms and disadvantages of {topic}?",
            f"What recent research or studies exist about {topic}?",
            f"What are the practical applications and real-world examples of {topic}?",
            f"What is the historical context and future outlook for {topic}?",
            f"Who are the key experts and what are their opinions on {topic}?"
        ]
        return sub_queries
    
    def _query_comet(self, query):
        """Query the Perplexity Comet API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": self.model,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are a expert research assistant. Provide comprehensive, well-structured information from reliable sources. Focus on factual accuracy and include key insights."
                    },
                    {
                        "role": "user",
                        "content": f"Please provide a detailed research summary about: {query}. Include key facts, data points, and insights from multiple perspectives."
                    }
                ],
                "max_tokens": 1000,
                "temperature": 0.2
            }
            
            response = requests.post(self.base_url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            return data['choices'][0]['message']['content']
            
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Error querying Comet: {str(e)}")
            return None