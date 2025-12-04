import React, { useEffect, useRef } from 'react';
import { useStore } from '../../store/useStore';
import { Play, Pause } from 'lucide-react';

export const VideoPlayer: React.FC = () => {
    const canvasRef = useRef<HTMLCanvasElement>(null);
    const { project, isPlaying, setIsPlaying, currentTime, setCurrentTime } = useStore();
    const requestRef = useRef<number>();
    const startTimeRef = useRef<number>();

    // Calculate total duration
    const totalDuration = project.scenes.reduce((acc, scene) => acc + scene.duration, 0);

    // Animation loop
    const animate = (timestamp: number) => {
        if (!startTimeRef.current) startTimeRef.current = timestamp - currentTime * 1000;

        const elapsed = (timestamp - startTimeRef.current) / 1000;

        if (elapsed >= totalDuration) {
            setIsPlaying(false);
            setCurrentTime(0);
            startTimeRef.current = undefined;
            return;
        }

        setCurrentTime(elapsed);
        renderFrame(elapsed);
        requestRef.current = requestAnimationFrame(animate);
    };

    // Render logic
    const renderFrame = (time: number) => {
        const canvas = canvasRef.current;
        if (!canvas) return;
        const ctx = canvas.getContext('2d');
        if (!ctx) return;

        // Clear canvas
        ctx.fillStyle = '#000';
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        // Find current scene
        let accumulatedTime = 0;
        const currentScene = project.scenes.find(scene => {
            if (time >= accumulatedTime && time < accumulatedTime + scene.duration) {
                return true;
            }
            accumulatedTime += scene.duration;
            return false;
        });

        if (currentScene && currentScene.imageUrl) {
            const img = new Image();
            img.src = currentScene.imageUrl;
            // Note: In a real app, we'd pre-load images to avoid flickering
            // For this MVP, if it's cached it might flicker on first load

            // Draw image (cover)
            const scale = Math.max(canvas.width / img.width, canvas.height / img.height);
            const x = (canvas.width - img.width * scale) / 2;
            const y = (canvas.height - img.height * scale) / 2;

            try {
                ctx.drawImage(img, x, y, img.width * scale, img.height * scale);
            } catch (e) {
                // Image might not be loaded yet
            }

            // Draw Subtitles with modern style
            if (currentScene.text) {
                // Subtle backdrop
                ctx.fillStyle = 'rgba(0, 0, 0, 0.4)';
                ctx.fillRect(0, canvas.height - 100, canvas.width, 100);

                ctx.font = 'bold 28px -apple-system, BlinkMacSystemFont, "SF Pro Display", Inter, sans-serif';
                ctx.fillStyle = '#ffffff';
                ctx.textAlign = 'center';
                ctx.textBaseline = 'middle';
                ctx.shadowColor = 'rgba(0, 0, 0, 0.5)';
                ctx.shadowBlur = 10;
                ctx.fillText(currentScene.text.substring(0, 50) + (currentScene.text.length > 50 ? '...' : ''), canvas.width / 2, canvas.height - 50);
                ctx.shadowBlur = 0;
            }
        }
    };

    // Handle Play/Pause
    useEffect(() => {
        if (isPlaying) {
            requestRef.current = requestAnimationFrame(animate);
        } else {
            if (requestRef.current) {
                cancelAnimationFrame(requestRef.current);
            }
            startTimeRef.current = undefined;
        }
        return () => {
            if (requestRef.current) cancelAnimationFrame(requestRef.current);
        };
    }, [isPlaying]);

    // Manual seek render
    useEffect(() => {
        if (!isPlaying) {
            renderFrame(currentTime);
        }
    }, [currentTime, project.scenes]);

    const togglePlay = () => {
        if (totalDuration === 0) return;
        setIsPlaying(!isPlaying);
    };

    const formatTime = (seconds: number) => {
        const mins = Math.floor(seconds / 60);
        const secs = Math.floor(seconds % 60);
        return `${mins}:${secs.toString().padStart(2, '0')}`;
    };

    return (
        <div className="flex flex-col gap-6 w-full max-w-4xl mx-auto">
            <div className="relative aspect-video bg-gradient-to-br from-gray-900 to-black rounded-3xl overflow-hidden shadow-bento-lg border-2 border-bento-border max-h-[420px]">
                <canvas
                    ref={canvasRef}
                    width={1280}
                    height={720}
                    className="w-full h-full object-contain"
                />

                {project.scenes.length === 0 && (
                    <div className="absolute inset-0 flex items-center justify-center text-bento-subtext flex-col gap-4">
                        <div className="w-20 h-20 rounded-3xl bg-white/10 backdrop-blur-sm flex items-center justify-center shadow-bento">
                            <Play className="w-10 h-10 text-white opacity-70" />
                        </div>
                        <span className="text-base font-medium">没有可播放的场景</span>
                    </div>
                )}
            </div>

            <div className="flex items-center gap-4 bg-white/85 backdrop-blur-bento p-4 rounded-2xl border border-bento-border shadow-bento hover:shadow-bento-hover transition-all duration-300">
                <button
                    onClick={togglePlay}
                    className="w-12 h-12 flex items-center justify-center bg-bento-accent hover:bg-bento-accent-hover text-white rounded-full transition-all duration-200 shadow-bento hover:shadow-bento-hover hover:scale-105"
                >
                    {isPlaying ? <Pause className="w-5 h-5" /> : <Play className="w-5 h-5 ml-0.5" />}
                </button>

                <div className="flex-1 flex items-center gap-4">
                    <span className="text-xs font-mono text-bento-subtext w-14 text-right tabular-nums font-semibold">{formatTime(currentTime)}</span>

                    <div className="flex-1 h-2 bg-gray-200 rounded-full relative group cursor-pointer overflow-hidden">
                        <div
                            className="absolute top-0 left-0 h-full bg-gradient-to-r from-bento-accent to-blue-600 rounded-full transition-all duration-200 shadow-sm"
                            style={{ width: `${(currentTime / Math.max(totalDuration, 1)) * 100}%` }}
                        />
                        <input
                            type="range"
                            min={0}
                            max={totalDuration}
                            step={0.1}
                            value={currentTime}
                            onChange={(e) => {
                                setIsPlaying(false);
                                setCurrentTime(parseFloat(e.target.value));
                            }}
                            className="absolute inset-0 w-full opacity-0 cursor-pointer"
                        />
                    </div>

                    <span className="text-xs font-mono text-bento-subtext w-14 tabular-nums font-semibold">{formatTime(totalDuration)}</span>
                </div>
            </div>
        </div>
    );
};
