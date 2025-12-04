import { create } from 'zustand';
import type { Project, Scene, Settings } from '../types';

interface AppState {
    project: Project;
    currentSceneId: string | null;
    isPlaying: boolean;
    currentTime: number; // Current playback time in seconds

    // Actions
    setProjectName: (name: string) => void;
    updateSettings: (settings: Partial<Settings>) => void;
    addScene: (scene: Scene) => void;
    updateScene: (id: string, updates: Partial<Scene>) => void;
    removeScene: (id: string) => void;
    reorderScenes: (startIndex: number, endIndex: number) => void;
    setCurrentSceneId: (id: string | null) => void;
    setIsPlaying: (isPlaying: boolean) => void;
    setCurrentTime: (time: number) => void;
}

const DEFAULT_SETTINGS: Settings = {
    resolution: '1080p',
    aspectRatio: '16:9',
    voiceId: 'default',
    bgmVolume: 0.5,
};

const INITIAL_PROJECT: Project = {
    id: 'default-project',
    name: '我的新视频',
    scenes: [],
    settings: DEFAULT_SETTINGS,
    createdAt: Date.now(),
    updatedAt: Date.now(),
};

export const useStore = create<AppState>((set) => ({
    project: INITIAL_PROJECT,
    currentSceneId: null,
    isPlaying: false,
    currentTime: 0,

    setProjectName: (name) =>
        set((state) => ({
            project: { ...state.project, name, updatedAt: Date.now() },
        })),

    updateSettings: (settings) =>
        set((state) => ({
            project: {
                ...state.project,
                settings: { ...state.project.settings, ...settings },
                updatedAt: Date.now(),
            },
        })),

    addScene: (scene) =>
        set((state) => ({
            project: {
                ...state.project,
                scenes: [...state.project.scenes, scene],
                updatedAt: Date.now(),
            },
        })),

    updateScene: (id, updates) =>
        set((state) => ({
            project: {
                ...state.project,
                scenes: state.project.scenes.map((scene) =>
                    scene.id === id ? { ...scene, ...updates } : scene
                ),
                updatedAt: Date.now(),
            },
        })),

    removeScene: (id) =>
        set((state) => ({
            project: {
                ...state.project,
                scenes: state.project.scenes.filter((scene) => scene.id !== id),
                updatedAt: Date.now(),
            },
        })),

    reorderScenes: (startIndex, endIndex) =>
        set((state) => {
            const newScenes = Array.from(state.project.scenes);
            const [removed] = newScenes.splice(startIndex, 1);
            newScenes.splice(endIndex, 0, removed);
            return {
                project: {
                    ...state.project,
                    scenes: newScenes,
                    updatedAt: Date.now(),
                },
            };
        }),

    setCurrentSceneId: (id) => set({ currentSceneId: id }),
    setIsPlaying: (isPlaying) => set({ isPlaying }),
    setCurrentTime: (time) => set({ currentTime: time }),
}));
