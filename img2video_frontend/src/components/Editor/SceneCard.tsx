import React, { useState } from 'react';
import type { Scene } from '../../types';
import { useStore } from '../../store/useStore';
import { Image as ImageIcon, Type, Wand2, Clock } from 'lucide-react';
import { aiService } from '../../services/ai';

interface SceneCardProps {
    scene: Scene;
}

export const SceneCard: React.FC<SceneCardProps> = ({ scene }) => {
    const { updateScene } = useStore();
    const [isGenerating, setIsGenerating] = useState(false);

    const handleImageUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
        const file = e.target.files?.[0];
        if (file) {
            const url = URL.createObjectURL(file);
            updateScene(scene.id, { imageUrl: url });
        }
    };

    const handleGenerateImage = async () => {
        if (!scene.text) return;
        setIsGenerating(true);
        try {
            const url = await aiService.generateImage(scene.text);
            updateScene(scene.id, { imageUrl: url, imagePrompt: scene.text });
        } catch (error) {
            console.error('Failed to generate image:', error);
        } finally {
            setIsGenerating(false);
        }
    };

    const handleGenerateScript = async () => {
        if (!scene.imageUrl) return;
        setIsGenerating(true);
        try {
            const text = await aiService.generateScript(scene.imageUrl);
            updateScene(scene.id, { text });
        } catch (error) {
            console.error('Failed to generate script:', error);
        } finally {
            setIsGenerating(false);
        }
    };

    const handleGenerateAudio = async () => {
        if (!scene.text) return;
        setIsGenerating(true);
        try {
            const { audioUrl, duration } = await aiService.generateSpeech(scene.text, 'default');
            updateScene(scene.id, { audioUrl, duration });
        } catch (error) {
            console.error('Failed to generate audio:', error);
        } finally {
            setIsGenerating(false);
        }
    };


    return (
        <div className="space-y-8 min-w-0">

            {/* Image Section */}
            <div className="space-y-4">
                <label className="flex items-center gap-2 text-sm font-semibold text-bento-subtext uppercase tracking-wide">
                    <ImageIcon className="w-4 h-4" />
                    视觉
                </label>

                <div className="aspect-video bg-gradient-to-br from-gray-100 to-gray-200 rounded-2xl border-2 border-bento-border hover:border-bento-accent/30 transition-all duration-300 relative overflow-hidden group shadow-bento">
                    {scene.imageUrl ? (
                        <img src={scene.imageUrl} alt="Scene" className="w-full h-full object-cover" />
                    ) : (
                        <div className="absolute inset-0 flex flex-col items-center justify-center text-bento-subtext">
                            <div className="w-16 h-16 rounded-2xl bg-white/60 backdrop-blur-sm flex items-center justify-center mb-3 shadow-bento">
                                <ImageIcon className="w-8 h-8 text-bento-accent" />
                            </div>
                            <span className="text-sm font-medium">上传或生成图片</span>
                        </div>
                    )}

                    <div className="absolute inset-0 bg-black/40 backdrop-blur-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-center justify-center gap-4">
                        <label className="cursor-pointer bg-white hover:bg-gray-50 text-bento-text px-5 py-2.5 rounded-full text-sm font-semibold transition-all duration-200 shadow-bento hover:shadow-bento-hover hover:scale-105">
                            上传
                            <input type="file" accept="image/*" className="hidden" onChange={handleImageUpload} />
                        </label>
                        <button
                            onClick={handleGenerateImage}
                            disabled={isGenerating || !scene.text}
                            className="bg-bento-accent hover:bg-bento-accent-hover text-white px-5 py-2.5 rounded-full text-sm font-semibold transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2 shadow-bento hover:shadow-bento-hover hover:scale-105"
                        >
                            <Wand2 className="w-4 h-4" />
                            生成
                        </button>
                    </div>
                </div>
            </div>

            {/* Text Section */}
            <div className="space-y-4">
                <div className="flex items-center justify-between">
                    <label className="flex items-center gap-2 text-sm font-semibold text-bento-subtext uppercase tracking-wide">
                        <Type className="w-4 h-4" />
                        脚本与配音
                    </label>
                    <button
                        onClick={handleGenerateScript}
                        disabled={isGenerating || !scene.imageUrl}
                        className="text-xs text-bento-accent hover:text-bento-accent-hover flex items-center gap-1.5 disabled:opacity-50 transition-colors font-semibold"
                    >
                        <Wand2 className="w-3 h-3" />
                        自动生成
                    </button>
                </div>

                <textarea
                    value={scene.text}
                    onChange={(e) => updateScene(scene.id, { text: e.target.value })}
                    placeholder="描述场景或编写脚本..."
                    className="w-full h-36 bg-white/60 backdrop-blur-sm border-2 border-bento-border rounded-2xl p-5 text-bento-text placeholder-bento-subtext focus:ring-2 focus:ring-bento-accent/30 focus:border-bento-accent resize-none transition-all duration-200 shadow-bento font-medium"
                />

                <div className="flex items-center gap-4">
                    <button
                        onClick={handleGenerateAudio}
                        disabled={isGenerating || !scene.text}
                        className="flex-1 bg-white/80 hover:bg-white backdrop-blur-sm border-2 border-bento-border hover:border-bento-accent/30 text-bento-text px-5 py-3 rounded-2xl text-sm font-semibold transition-all duration-200 disabled:opacity-50 flex items-center justify-center gap-2 shadow-bento hover:shadow-bento-hover"
                    >
                        <Wand2 className="w-4 h-4" />
                        生成配音
                    </button>

                    <div className="flex items-center gap-2 bg-white/80 backdrop-blur-sm px-4 py-3 rounded-2xl border-2 border-bento-border shadow-bento">
                        <Clock className="w-4 h-4 text-bento-accent" />
                        <span className="text-sm text-bento-text font-mono font-semibold">{scene.duration.toFixed(1)}秒</span>
                    </div>
                </div>
            </div>
        </div>
    );
};
