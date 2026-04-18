import { useState, useEffect } from "react";
import { FileText, Book, Calendar, CheckSquare, Lightbulb, Save, Menu, X, Plus, Trash2 } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Tabs, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Input } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { useI18n } from "@/i18n";

export default function WritingPage() {
  const [novel, setNovel] = useState({
    id: "1",
    title: "我的长篇小说",
    chapters: [
      { id: "1", title: "第一章 开始", content: "这是第一章的内容...", wordCount: 1200 },
      { id: "2", title: "第二章 发展", content: "这是第二章的内容...", wordCount: 1500 },
      { id: "3", title: "第三章 高潮", content: "这是第三章的内容...", wordCount: 2000 },
    ],
    outline: "小说大纲...",
    plan: {
      totalWords: 1000000,
      currentWords: 4700,
      dailyTarget: 5000,
      deadline: "2026-12-31",
      progress: 0.47,
    },
  });
  const [activeChapter, setActiveChapter] = useState(novel.chapters[0]);
  const [showSidebar, setShowSidebar] = useState(true);
  const [loading, setLoading] = useState(false);
  const { t } = useI18n();

  // 加载小说数据
  useEffect(() => {
    const loadNovel = async () => {
      try {
        setLoading(true);
        const response = await fetch('/v1/writing/novels/1');
        if (response.ok) {
          const data = await response.json();
          setNovel(data);
          if (data.chapters.length > 0) {
            setActiveChapter(data.chapters[0]);
          }
        }
      } catch (error) {
        console.error('Failed to load novel:', error);
      } finally {
        setLoading(false);
      }
    };

    loadNovel();
  }, []);

  // 保存小说数据
  const saveNovel = async () => {
    try {
      setLoading(true);
      const response = await fetch(`/v1/writing/novels/${novel.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(novel),
      });
      if (response.ok) {
        console.log('Novel saved successfully');
      }
    } catch (error) {
      console.error('Failed to save novel:', error);
    } finally {
      setLoading(false);
    }
  };

  // 保存章节数据
  const saveChapter = async (chapter: any) => {
    try {
      setLoading(true);
      const response = await fetch(`/v1/writing/chapters/${chapter.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(chapter),
      });
      if (response.ok) {
        console.log('Chapter saved successfully');
      }
    } catch (error) {
      console.error('Failed to save chapter:', error);
    } finally {
      setLoading(false);
    }
  };

  // 添加章节
  const addChapter = async () => {
    try {
      setLoading(true);
      const response = await fetch(`/v1/writing/novels/${novel.id}/chapters`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ title: `第${novel.chapters.length + 1}章`, content: '' }),
      });
      if (response.ok) {
        const newChapter = await response.json();
        const updatedChapters = [...novel.chapters, newChapter];
        const totalWords = updatedChapters.reduce((sum, chapter) => sum + chapter.wordCount, 0);
        setNovel({
          ...novel,
          chapters: updatedChapters,
          plan: {
            ...novel.plan,
            currentWords: totalWords,
            progress: totalWords / novel.plan.totalWords,
          },
        });
        setActiveChapter(newChapter);
      }
    } catch (error) {
      console.error('Failed to add chapter:', error);
    } finally {
      setLoading(false);
    }
  };

  // 删除章节
  const deleteChapter = async (chapterId: string) => {
    try {
      setLoading(true);
      const response = await fetch(`/v1/writing/chapters/${chapterId}`, {
        method: 'DELETE',
      });
      if (response.ok) {
        const updatedChapters = novel.chapters.filter(chapter => chapter.id !== chapterId);
        const totalWords = updatedChapters.reduce((sum, chapter) => sum + chapter.wordCount, 0);
        setNovel({
          ...novel,
          chapters: updatedChapters,
          plan: {
            ...novel.plan,
            currentWords: totalWords,
            progress: totalWords / novel.plan.totalWords,
          },
        });
        if (activeChapter.id === chapterId && updatedChapters.length > 0) {
          setActiveChapter(updatedChapters[0]);
        } else if (updatedChapters.length === 0) {
          setActiveChapter({ id: '', title: '', content: '', wordCount: 0 });
        }
      }
    } catch (error) {
      console.error('Failed to delete chapter:', error);
    } finally {
      setLoading(false);
    }
  };

  // AI辅助功能
  const generateContinuation = async () => {
    try {
      setLoading(true);
      const response = await fetch('/v1/writing/ai/continue', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ content: activeChapter.content }),
      });
      if (response.ok) {
        const data = await response.json();
        handleContentChange(activeChapter.content + '\n' + data.continuation);
        saveChapter({ ...activeChapter, content: activeChapter.content + '\n' + data.continuation, wordCount: activeChapter.content.length + data.continuation.length });
      }
    } catch (error) {
      console.error('Failed to generate continuation:', error);
    } finally {
      setLoading(false);
    }
  };

  const generateIdeas = async (topic: string) => {
    try {
      setLoading(true);
      const response = await fetch('/v1/writing/ai/ideas', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ topic }),
      });
      if (response.ok) {
        const data = await response.json();
        // 显示灵感结果
        console.log('Ideas:', data.ideas);
      }
    } catch (error) {
      console.error('Failed to generate ideas:', error);
    } finally {
      setLoading(false);
    }
  };

  const improveOutline = async () => {
    try {
      setLoading(true);
      const response = await fetch('/v1/writing/ai/outline', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ outline: novel.outline }),
      });
      if (response.ok) {
        const data = await response.json();
        setNovel({ ...novel, outline: data.outline });
        saveNovel();
      }
    } catch (error) {
      console.error('Failed to improve outline:', error);
    } finally {
      setLoading(false);
    }
  };

  const checkGrammar = async () => {
    try {
      setLoading(true);
      const response = await fetch('/v1/writing/ai/check', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ content: activeChapter.content }),
      });
      if (response.ok) {
        const data = await response.json();
        // 显示语法检查结果
        console.log('Grammar check:', data.feedback);
      }
    } catch (error) {
      console.error('Failed to check grammar:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleContentChange = (content: string) => {
    const updatedChapters = novel.chapters.map(chapter => 
      chapter.id === activeChapter.id 
        ? { ...chapter, content, wordCount: content.length } 
        : chapter
    );
    const totalWords = updatedChapters.reduce((sum, chapter) => sum + chapter.wordCount, 0);
    setNovel({
      ...novel,
      chapters: updatedChapters,
      plan: {
        ...novel.plan,
        currentWords: totalWords,
        progress: totalWords / novel.plan.totalWords,
      },
    });
    setActiveChapter({ ...activeChapter, content, wordCount: content.length });
    // 自动保存章节
    if (activeChapter.id) {
      saveChapter({ ...activeChapter, content, wordCount: content.length });
    }
  };

  const handleChapterChange = (chapterId: string) => {
    const chapter = novel.chapters.find(ch => ch.id === chapterId);
    if (chapter) {
      setActiveChapter(chapter);
    }
  };

  return (
    <div className="flex min-h-screen flex-col bg-background text-foreground">
      {/* Header */}
      <header className="fixed top-0 left-0 right-0 z-40 border-b border-border bg-background/90 backdrop-blur-sm">
        <div className="mx-auto flex h-12 max-w-[1400px] items-stretch">
          <div className="flex items-center border-r border-border px-3 sm:px-5 shrink-0">
            <Button 
              variant="ghost" 
              size="icon" 
              className="mr-2" 
              onClick={() => setShowSidebar(!showSidebar)}
            >
              {showSidebar ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
            </Button>
            <span className="font-collapse text-lg sm:text-xl font-bold tracking-wider uppercase blend-lighter">
              写作助手
            </span>
          </div>

          <div className="flex items-center flex-1 px-4">
            <Input 
              value={novel.title} 
              onChange={(e) => setNovel({ ...novel, title: e.target.value })} 
              className="text-lg font-medium bg-transparent border-0 focus-visible:ring-0"
              placeholder="输入小说标题"
            />
          </div>

          <div className="ml-auto flex items-center gap-2 px-2 sm:px-4">
            <Button variant="ghost" size="sm" className="flex items-center gap-1" onClick={saveNovel} disabled={loading}>
                <Save className="h-4 w-4" />
                {loading ? '保存中...' : '保存'}
              </Button>
            <Button variant="default" size="sm">
              AI 辅助
            </Button>
          </div>
        </div>
      </header>

      <div className="flex flex-1 pt-12">
        {/* Sidebar */}
        {showSidebar && (
          <aside className="w-64 border-r border-border bg-background/90 backdrop-blur-sm p-4 overflow-y-auto">
            <div className="mb-6">
              <h3 className="text-sm font-medium uppercase tracking-wider mb-3">章节</h3>
              <div className="space-y-2">
                {novel.chapters.map(chapter => (
                  <div 
                    key={chapter.id}
                    className={`p-2 rounded-md cursor-pointer transition-colors ${activeChapter.id === chapter.id ? 'bg-primary/10 text-primary' : 'hover:bg-muted'}`}
                  >
                    <div className="flex justify-between items-start">
                      <div onClick={() => handleChapterChange(chapter.id)} className="flex-1">
                        <div className="font-medium text-sm">{chapter.title}</div>
                        <div className="text-xs text-muted-foreground">{chapter.wordCount} 字</div>
                      </div>
                      <Button 
                        variant="ghost" 
                        size="icon" 
                        className="h-8 w-8" 
                        onClick={() => deleteChapter(chapter.id)}
                      >
                        <Trash2 className="h-4 w-4" />
                      </Button>
                    </div>
                  </div>
                ))}
                <Button variant="ghost" size="sm" className="w-full justify-start" onClick={addChapter}>
                  <Plus className="h-4 w-4 mr-2" />
                  添加章节
                </Button>
              </div>
            </div>

            <div className="mb-6">
              <h3 className="text-sm font-medium uppercase tracking-wider mb-3">写作计划</h3>
              <Card>
                <CardHeader className="pb-2">
                  <CardTitle className="text-sm">进度概览</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    <div>
                      <div className="flex justify-between text-xs mb-1">
                        <span>总进度</span>
                        <span>{Math.round(novel.plan.progress * 100)}%</span>
                      </div>
                      <div className="h-2 bg-muted rounded-full overflow-hidden">
                        <div 
                          className="h-full bg-primary rounded-full" 
                          style={{ width: `${novel.plan.progress * 100}%` }}
                        />
                      </div>
                    </div>
                    <div className="text-xs space-y-1">
                      <div className="flex justify-between">
                        <span>已完成</span>
                        <span>{novel.plan.currentWords.toLocaleString()} 字</span>
                      </div>
                      <div className="flex justify-between">
                        <span>目标</span>
                        <span>{novel.plan.totalWords.toLocaleString()} 字</span>
                      </div>
                      <div className="flex justify-between">
                        <span>每日目标</span>
                        <span>{novel.plan.dailyTarget} 字</span>
                      </div>
                      <div className="flex justify-between">
                        <span>截止日期</span>
                        <span>{novel.plan.deadline}</span>
                      </div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </div>
          </aside>
        )}

        {/* Main content */}
        <main className="flex-1 p-6 overflow-y-auto">
          <Tabs defaultValue="write" className="w-full">
            {(activeTab, setActiveTab) => (
              <>
                <TabsList className="mb-6">
                  <TabsTrigger 
                    active={activeTab === "write"} 
                    value="write" 
                    onClick={() => setActiveTab("write")}
                    className="flex items-center gap-1"
                  >
                    <FileText className="h-4 w-4" />
                    写作
                  </TabsTrigger>
                  <TabsTrigger 
                    active={activeTab === "outline"} 
                    value="outline" 
                    onClick={() => setActiveTab("outline")}
                    className="flex items-center gap-1"
                  >
                    <Book className="h-4 w-4" />
                    大纲
                  </TabsTrigger>
                  <TabsTrigger 
                    active={activeTab === "plan"} 
                    value="plan" 
                    onClick={() => setActiveTab("plan")}
                    className="flex items-center gap-1"
                  >
                    <Calendar className="h-4 w-4" />
                    计划
                  </TabsTrigger>
                  <TabsTrigger 
                    active={activeTab === "ai"} 
                    value="ai" 
                    onClick={() => setActiveTab("ai")}
                    className="flex items-center gap-1"
                  >
                    <Lightbulb className="h-4 w-4" />
                    AI 辅助
                  </TabsTrigger>
                </TabsList>

                {activeTab === "write" && (
                  <div className="space-y-6">
                    <div className="space-y-4">
                      <Input 
                        value={activeChapter.title} 
                        onChange={(e) => {
                          const updatedChapters = novel.chapters.map(chapter => 
                            chapter.id === activeChapter.id 
                              ? { ...chapter, title: e.target.value } 
                              : chapter
                          );
                          setNovel({ ...novel, chapters: updatedChapters });
                          setActiveChapter({ ...activeChapter, title: e.target.value });
                        }}
                        className="text-xl font-medium"
                        placeholder="章节标题"
                      />
                      <div className="relative">
                        <textarea
                          value={activeChapter.content}
                          onChange={(e) => handleContentChange(e.target.value)}
                          className="w-full h-[600px] p-4 border border-border rounded-md bg-background focus:outline-none focus:ring-2 focus:ring-primary resize-none"
                          placeholder="开始写作..."
                        />
                        <div className="absolute bottom-4 right-4 text-xs text-muted-foreground">
                          {activeChapter.wordCount} 字
                        </div>
                      </div>
                    </div>
                  </div>
                )}

                {activeTab === "outline" && (
                  <div className="space-y-4">
                    <textarea
                      value={novel.outline}
                      onChange={(e) => setNovel({ ...novel, outline: e.target.value })}
                      className="w-full h-[600px] p-4 border border-border rounded-md bg-background focus:outline-none focus:ring-2 focus:ring-primary resize-none"
                      placeholder="输入小说大纲..."
                    />
                  </div>
                )}

                {activeTab === "plan" && (
                  <div className="space-y-6">
                    <Card>
                      <CardHeader>
                        <CardTitle>长期写作计划</CardTitle>
                      </CardHeader>
                      <CardContent className="space-y-4">
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                          <div>
                            <label className="block text-sm font-medium mb-1">总字数目标</label>
                            <Input 
                              type="number" 
                              value={novel.plan.totalWords} 
                              onChange={(e) => setNovel({ 
                                ...novel, 
                                plan: { 
                                  ...novel.plan, 
                                  totalWords: parseInt(e.target.value) || 0,
                                  progress: novel.plan.currentWords / (parseInt(e.target.value) || 1),
                                } 
                              })}
                            />
                          </div>
                          <div>
                            <label className="block text-sm font-medium mb-1">每日写作目标</label>
                            <Input 
                              type="number" 
                              value={novel.plan.dailyTarget} 
                              onChange={(e) => setNovel({ 
                                ...novel, 
                                plan: { 
                                  ...novel.plan, 
                                  dailyTarget: parseInt(e.target.value) || 0 
                                } 
                              })}
                            />
                          </div>
                          <div className="md:col-span-2">
                            <label className="block text-sm font-medium mb-1">截止日期</label>
                            <Input 
                              type="date" 
                              value={novel.plan.deadline} 
                              onChange={(e) => setNovel({ 
                                ...novel, 
                                plan: { 
                                  ...novel.plan, 
                                  deadline: e.target.value 
                                } 
                              })}
                            />
                          </div>
                        </div>
                        
                        <div className="mt-6">
                          <h4 className="text-sm font-medium mb-2">写作进度</h4>
                          <div className="h-4 bg-muted rounded-full overflow-hidden">
                            <div 
                              className="h-full bg-primary rounded-full" 
                              style={{ width: `${novel.plan.progress * 100}%` }}
                            />
                          </div>
                          <div className="flex justify-between text-xs mt-1">
                            <span>已完成: {novel.plan.currentWords.toLocaleString()} 字</span>
                            <span>剩余: {(novel.plan.totalWords - novel.plan.currentWords).toLocaleString()} 字</span>
                          </div>
                        </div>
                      </CardContent>
                    </Card>
                  </div>
                )}

                {activeTab === "ai" && (
                  <div className="space-y-6">
                    <Card>
                      <CardHeader>
                        <CardTitle>AI 写作辅助</CardTitle>
                      </CardHeader>
                      <CardContent className="space-y-4">
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                          <Button variant="default" className="w-full" onClick={() => generateIdeas(novel.title)} disabled={loading}>
                            <Lightbulb className="h-4 w-4 mr-2" />
                            生成灵感
                          </Button>
                          <Button variant="default" className="w-full" onClick={generateContinuation} disabled={loading}>
                            <FileText className="h-4 w-4 mr-2" />
                            续写内容
                          </Button>
                          <Button variant="default" className="w-full" onClick={improveOutline} disabled={loading}>
                            <Book className="h-4 w-4 mr-2" />
                            完善大纲
                          </Button>
                          <Button variant="default" className="w-full" onClick={checkGrammar} disabled={loading}>
                            <CheckSquare className="h-4 w-4 mr-2" />
                            语法检查
                          </Button>
                        </div>
                        
                        <div className="mt-4">
                          <label className="block text-sm font-medium mb-1">AI 提示</label>
                          <textarea
                            className="w-full h-32 p-4 border border-border rounded-md bg-background focus:outline-none focus:ring-2 focus:ring-primary resize-none"
                            placeholder="输入AI提示..."
                          />
                          <Button variant="default" className="mt-2">
                            发送
                          </Button>
                        </div>
                      </CardContent>
                    </Card>
                  </div>
                )}
              </>
            )}
          </Tabs>
        </main>
      </div>
    </div>
  );
}
