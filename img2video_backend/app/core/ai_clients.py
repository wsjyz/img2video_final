from abc import ABC, abstractmethod
from typing import Dict, Any, List, Tuple


class BaseAIClient(ABC):
    @abstractmethod
    def generate_image(self, prompt: str, scene_id: str) -> Dict[str, Any]:
        pass
    
    @abstractmethod
    def generate_script(self, image_url: str, scene_id: str) -> Dict[str, Any]:
        pass
    
    @abstractmethod
    def generate_audio(self, text: str, voice_id: str, scene_id: str) -> Dict[str, Any]:
        pass


class MockAIClient(BaseAIClient):
    """Mock implementation for development and testing"""
    
    def generate_image(self, prompt: str, scene_id: str) -> Dict[str, Any]:
        return {
            "imageUrl": f"https://example.com/mock/image/{scene_id}.jpg",
            "prompt": prompt
        }
    
    def generate_script(self, image_url: str, scene_id: str) -> Dict[str, Any]:
        return {
            "text": f"这是为场景 {scene_id} 生成的脚本内容。"
        }
    
    def generate_audio(self, text: str, voice_id: str, scene_id: str) -> Dict[str, Any]:
        return {
            "audioUrl": f"https://example.com/mock/audio/{scene_id}.mp3",
            "duration": 5.0,
            "subtitles": [
                {"start": 0.0, "end": 2.5, "text": text[:10]},
                {"start": 2.5, "end": 5.0, "text": text[10:] if len(text) > 10 else ""}
            ]
        }


class EdgeTTSClient(BaseAIClient):
    """Real implementation using Edge TTS and WhisperX"""
    
    def generate_image(self, prompt: str, scene_id: str) -> Dict[str, Any]:
        # TODO: Implement real image generation
        raise NotImplementedError("Image generation not implemented yet")
    
    def generate_script(self, image_url: str, scene_id: str) -> Dict[str, Any]:
        # TODO: Implement real script generation
        raise NotImplementedError("Script generation not implemented yet")
    
    def generate_audio(self, text: str, voice_id: str, scene_id: str) -> Dict[str, Any]:
        # TODO: Implement real audio generation with Edge TTS and WhisperX
        raise NotImplementedError("Audio generation not implemented yet")


# Factory to get the appropriate AI client
def get_ai_client() -> BaseAIClient:
    # For now, use Mock client
    return MockAIClient()
