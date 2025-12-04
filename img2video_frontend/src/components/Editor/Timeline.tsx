import React from 'react';
import { useStore } from '../../store/useStore';
import { clsx } from 'clsx';
import { GripVertical, Pencil, Trash2 } from 'lucide-react';

export const Timeline: React.FC = () => {
    const { project, currentSceneId, setCurrentSceneId, reorderScenes, removeScene } = useStore();

    const handleDragStart = (e: React.DragEvent, index: number) => {
        e.dataTransfer.setData('text/plain', index.toString());
    };

    const handleDragOver = (e: React.DragEvent) => {
        e.preventDefault();
    };

    const handleDrop = (e: React.DragEvent, targetIndex: number) => {
        e.preventDefault();
        const startIndex = parseInt(e.dataTransfer.getData('text/plain'), 10);
        if (startIndex !== targetIndex) {
            reorderScenes(startIndex, targetIndex);
        }
    };


    return (
        <div className="h-full overflow-x-auto flex items-center px-2 gap-4 custom-scrollbar">
            {project.scenes.map((scene, index) => (
                <div
                    key={scene.id}
                    draggable
                    onDragStart={(e) => handleDragStart(e, index)}
                    onDragOver={handleDragOver}
                    onDrop={(e) => handleDrop(e, index)}
                    onClick={() => setCurrentSceneId(scene.id)}
                    className={clsx(
                        "flex-shrink-0 w-52 h-36 rounded-2xl border-2 overflow-hidden relative cursor-pointer group transition-all duration-300 shadow-bento",
                        currentSceneId === scene.id
                            ? "border-bento-accent ring-4 ring-bento-accent/20 shadow-bento-hover scale-105"
                            : "border-bento-border hover:border-bento-accent/50 bg-white/40 backdrop-blur-sm hover:shadow-bento-hover"
                    )}
                >
                    {scene.imageUrl ? (
                        <img src={scene.imageUrl} alt="" className="w-full h-full object-cover" />
                    ) : (
                        <div className="w-full h-full flex items-center justify-center text-bento-subtext text-sm p-3 text-center bg-gradient-to-br from-gray-100 to-gray-200">
                            <div className="text-center">
                                <div className="text-2xl mb-1">📷</div>
                                <div className="text-xs font-medium">{scene.text || "空场景"}</div>
                            </div>
                        </div>
                    )}

                    <div className="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 via-black/60 to-transparent p-4 flex items-center justify-between">
                        <span className="text-xs text-white font-bold bg-bento-accent/90 backdrop-blur-sm px-2.5 py-1 rounded-full shadow-bento">{index + 1}</span>
                        <span className="text-xs text-white font-semibold font-mono bg-black/40 backdrop-blur-sm px-2.5 py-1 rounded-full">{scene.duration.toFixed(1)}s</span>
                    </div>

                    <div className="absolute top-3 right-3 flex flex-col gap-2 items-end opacity-0 group-hover:opacity-100 transition-all duration-200">
                        <div className="flex gap-2">
                            <button
                                onClick={(e) => {
                                    e.stopPropagation();
                                    setCurrentSceneId(scene.id);
                                }}
                                className="p-1.5 rounded-lg bg-white/90 text-bento-text shadow-bento hover:bg-white hover:scale-105 transition-all duration-200"
                                title="编辑场景"
                            >
                                <Pencil className="w-4 h-4" />
                            </button>
                            <button
                                onClick={(e) => {
                                    e.stopPropagation();
                                    removeScene(scene.id);
                                }}
                                className="p-1.5 rounded-lg bg-white/90 text-red-500 shadow-bento hover:bg-white hover:scale-105 transition-all duration-200"
                                title="删除场景"
                            >
                                <Trash2 className="w-4 h-4" />
                            </button>
                        </div>
                        <div className="cursor-grab active:cursor-grabbing p-1.5 bg-white/90 backdrop-blur-sm rounded-xl shadow-bento">
                            <GripVertical className="w-4 h-4 text-bento-text" />
                        </div>
                    </div>
                </div>
            ))}

            {project.scenes.length === 0 && (
                <div className="w-full text-center text-bento-subtext text-sm font-medium">
                    时间轴为空。添加场景开始。
                </div>
            )}
        </div>
    );
};
