export interface Scene {
    id: string;
    imageUrl: string;
    imagePrompt?: string; // The prompt used to generate the image
    text: string; // The user input text or image description
    audioUrl?: string; // TTS output
    duration: number; // Duration in seconds
    transition: 'fade' | 'slide' | 'none';
}

export interface Settings {
    resolution: '720p' | '1080p' | '4k';
    aspectRatio: '16:9' | '9:16';
    voiceId: string;
    bgmUrl?: string;
    bgmVolume: number; // 0-1
}

export interface Project {
    id: string;
    name: string;
    scenes: Scene[];
    settings: Settings;
    createdAt: number;
    updatedAt: number;
}
