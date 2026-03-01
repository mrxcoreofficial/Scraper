import openai
import json
import time
from typing import Dict, Any, Union
import config
from utils.logger import setup_logger

logger = setup_logger(__name__)

class NvidiaAIClient:
    """
    Wrapper for Nvidia API with MiniMax 2.5 model.
    Provides retry logic, JSON parsing, and temperature control.
    """
    
    def __init__(self):
        self.client = openai.OpenAI(
            base_url=config.NVIDIA_BASE_URL,
            api_key=config.NVIDIA_API_KEY
        )
        self.model = config.MINIMAX_MODEL
    
    def generate(
        self, 
        prompt: str, 
        temperature: float = 0.7,
        max_tokens: int = 2000,
        expect_json: bool = False
    ) -> Union[str, Dict[str, Any]]:
        """
        Generate text using MiniMax 2.5 via Nvidia API.
        
        Args:
            prompt: The prompt to send to the model
            temperature: 0.1 for classification, 0.7 for creative content
            max_tokens: Maximum tokens in response
            expect_json: If True, tries to parse response as JSON
        
        Returns:
            String response or parsed JSON dict
        """
        max_retries = 3
        retry_delays = [2, 4, 8]  # Exponential backoff
        
        for attempt in range(max_retries):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "user", "content": prompt}
                    ],
                    temperature=temperature,
                    max_tokens=max_tokens
                )
                
                content = response.choices[0].message.content
                
                if expect_json:
                    return self._parse_json(content)
                
                return content
                
            except openai.RateLimitError as e:
                if attempt < max_retries - 1:
                    delay = retry_delays[attempt]
                    logger.warning(f"Rate limit hit. Retrying in {delay}s... (Attempt {attempt + 1}/{max_retries})")
                    time.sleep(delay)
                else:
                    logger.error(f"Rate limit exceeded after {max_retries} attempts")
                    raise
            
            except Exception as e:
                logger.error(f"AI generation failed: {str(e)}")
                if attempt < max_retries - 1:
                    time.sleep(retry_delays[attempt])
                else:
                    raise
        
        return "" if not expect_json else {}
    
    def _parse_json(self, content: str) -> Dict[str, Any]:
        """
        Parse JSON from AI response, handling markdown code fences.
        """
        try:
            # Remove markdown code fences if present
            content = content.strip()
            if content.startswith('```'):
                # Find the first newline after opening fence
                first_newline = content.find('\n')
                # Find the closing fence
                last_fence = content.rfind('```')
                if first_newline != -1 and last_fence != -1:
                    content = content[first_newline+1:last_fence].strip()
            
            return json.loads(content)
        
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON from AI response: {str(e)}")
            logger.debug(f"Raw content: {content}")
            return {}
    
    def generate_with_system(self, system_message: str, user_prompt: str, **kwargs) -> Union[str, Dict[str, Any]]:
        """
        Generate with both system and user messages.
        """
        max_retries = 3
        retry_delays = [2, 4, 8]
        
        for attempt in range(max_retries):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_message},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=kwargs.get('temperature', 0.7),
                    max_tokens=kwargs.get('max_tokens', 2000)
                )
                
                content = response.choices[0].message.content
                
                if kwargs.get('expect_json', False):
                    return self._parse_json(content)
                
                return content
                
            except openai.RateLimitError:
                if attempt < max_retries - 1:
                    time.sleep(retry_delays[attempt])
                else:
                    raise
            except Exception as e:
                logger.error(f"AI generation failed: {str(e)}")
                if attempt < max_retries - 1:
                    time.sleep(retry_delays[attempt])
                else:
                    raise
        
        return "" if not kwargs.get('expect_json') else {}


# Global client instance
ai_client = NvidiaAIClient()
