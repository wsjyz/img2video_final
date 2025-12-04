import { Layout } from './components/Layout';
import { Timeline } from './components/Editor/Timeline';
import { VideoPlayer } from './components/Player/VideoPlayer';
import { SceneCard } from './components/Editor/SceneCard';
import { useStore } from './store/useStore';
import { Plus } from 'lucide-react';
import { v4 as uuidv4 } from 'uuid';

function App() {
  const { project, addScene, currentSceneId, setCurrentSceneId } = useStore();

  const handleAddScene = () => {
    const newScene = {
      id: uuidv4(),
      imageUrl: '',
      text: '',
      duration: 3,
      transition: 'fade' as const,
    };
    addScene(newScene);
    setCurrentSceneId(newScene.id);
  };

  const currentScene = project.scenes.find(s => s.id === currentSceneId);

  return (
    <Layout>
      <div className="grid grid-cols-12 grid-rows-[minmax(0,1fr)_auto] gap-6 h-full p-8 overflow-hidden">
        {/* Left Panel: Editor */}
        <div className="col-span-4 row-span-1 flex flex-col min-h-0">
          <div className="flex-1 min-h-0 bg-bento-card backdrop-blur-bento rounded-bento-lg border border-bento-border p-8 flex flex-col shadow-bento hover:shadow-bento-hover transition-all duration-300">
            <div className="flex items-center justify-between mb-6 flex-shrink-0 gap-4">
              <h2 className="text-2xl font-semibold text-bento-text">场景</h2>
              <button
                onClick={handleAddScene}
                className="flex items-center gap-2 bg-bento-accent hover:bg-bento-accent-hover text-white px-4 py-2 rounded-full transition-all duration-200 shadow-bento hover:shadow-bento-hover hover:scale-105 text-sm font-semibold"
              >
                <Plus className="w-4 h-4" />
                新增场景
              </button>
            </div>
            <div className="flex-1 min-h-0 overflow-y-auto pr-2 custom-scrollbar">
              {currentScene ? (
                <SceneCard scene={currentScene} />
              ) : (
                <div className="h-full flex flex-col items-center justify-center text-bento-subtext gap-6">
                  <div className="w-20 h-20 rounded-3xl bg-gradient-to-br from-blue-100 to-purple-100 flex items-center justify-center">
                    <Plus className="w-10 h-10 text-bento-accent" />
                  </div>
                  <p className="text-base">选择一个场景进行编辑或创建新场景</p>
                  <button
                    onClick={handleAddScene}
                    className="flex items-center gap-2 bg-bento-accent hover:bg-bento-accent-hover text-white px-8 py-4 rounded-full transition-all duration-200 shadow-bento hover:shadow-bento-hover hover:scale-105 font-semibold"
                  >
                    <Plus className="w-5 h-5" />
                    创建新场景
                  </button>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Right Panel: Preview */}
        <div className="col-span-8 row-span-1 min-h-[380px] bg-bento-card backdrop-blur-bento rounded-bento-lg border border-bento-border p-6 flex items-center justify-center relative overflow-hidden shadow-bento-lg hover:shadow-bento-hover transition-all duration-300 group">
          <div className="absolute inset-0 bg-gradient-to-br from-blue-50/50 to-purple-50/30 opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none" />
          <VideoPlayer />
        </div>

        {/* Bottom Panel: Timeline */}
        <div className="col-span-12 row-span-1 min-h-0 bg-bento-card backdrop-blur-bento rounded-bento-lg border border-bento-border p-5 shadow-bento hover:shadow-bento-hover transition-all duration-300">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-bento-text">时间轴</h3>
            <span className="text-sm text-bento-subtext">共 {project.scenes.length} 个场景</span>
          </div>
          <div className="h-40">
            <Timeline />
          </div>
        </div>
      </div>
    </Layout>
  );
}

export default App;
