import React from 'react';
import { Video, Settings, Download } from 'lucide-react';
import { useStore } from '../store/useStore';

interface LayoutProps {
    children: React.ReactNode;
}

export const Layout: React.FC<LayoutProps> = ({ children }) => {
    const { project } = useStore();

    return (
        <div className="h-screen bg-bento-bg text-bento-text flex flex-col overflow-hidden font-sans selection:bg-bento-accent/20">
            <header className="h-20 flex items-center justify-between px-8 bg-white/60 backdrop-blur-bento border-b border-bento-border z-50 sticky top-0">
                <div className="flex items-center gap-4">
                    <div className="w-10 h-10 rounded-2xl bg-gradient-to-br from-blue-500 to-blue-600 flex items-center justify-center shadow-bento">
                        <Video className="w-5 h-5 text-white" />
                    </div>
                    <span className="font-semibold text-xl tracking-tight text-bento-text">AI 视频生成器</span>
                </div>

                <div className="flex items-center gap-3">
                    <div className="px-5 py-2.5 rounded-full bg-white/80 backdrop-blur-sm border border-bento-border text-sm text-bento-subtext flex items-center gap-2 shadow-bento">
                        <span>项目：</span>
                        <span className="text-bento-text font-semibold">{project.name}</span>
                    </div>
                    <button className="p-3 hover:bg-white/60 rounded-2xl transition-all duration-200 text-bento-subtext hover:text-bento-text backdrop-blur-sm">
                        <Settings className="w-5 h-5" />
                    </button>
                    <button className="flex items-center gap-2 bg-bento-accent hover:bg-bento-accent-hover text-white px-6 py-2.5 rounded-full text-sm font-semibold transition-all duration-200 shadow-bento hover:shadow-bento-hover hover:scale-105">
                        <Download className="w-4 h-4" />
                        导出
                    </button>
                </div>
            </header>

            <main className="flex-1 min-h-0 overflow-hidden relative">
                {children}
            </main>
        </div>
    );
};
