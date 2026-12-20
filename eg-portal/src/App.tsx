import { useEffect, useMemo, useRef, useState } from 'react';
import {
  Archive,
  ArrowRight,
  BookOpen,
  Check,
  CheckCircle2,
  Compass,
  Copy,
  Download,
  FolderOpen,
  GraduationCap,
  Layers,
  Lock,
  Play,
  Search,
  ShieldAlert,
  ShieldCheck,
  SlidersHorizontal,
  Terminal,
  X,
} from 'lucide-react';
import GlassFolder, { type FolderFile } from '@/components/ui/glass-folder-cards';
import { chapters, MASTER_ZIP_URL, type ChapterData } from '@/data/chapters';

const TOTAL_SCRIPTS = chapters.reduce((sum, ch) => sum + ch.files.length, 0);

const HERO_PILLS = [
  `${TOTAL_SCRIPTS} Verified .scr Scripts`,
  'Metric acadiso.dwt',
  'First Angle Projection',
  '6 Downloadable .zip Bundles',
] as const;

const AUTOCAD_STEPS = [
  {
    step: 'Step 01',
    title: 'Open AutoCAD (acadiso.dwt)',
    description:
      'Launch AutoCAD and start a new drawing using the metric acadiso.dwt template so millimeter units, layers, and linetypes align automatically.',
    code: 'NEW -> acadiso.dwt',
    icon: Compass,
  },
  {
    step: 'Step 02',
    title: 'Download the .scr Script',
    description:
      'Pick any question from the chapter folders or explorer above to download its .scr file, or grab the complete 36-script bundle as a .zip.',
    code: 'Q1_Pentagonal_Prism.scr',
    icon: Download,
  },
  {
    step: 'Step 03',
    title: 'Drag & Drop or Run SCRIPT',
    description:
      'Drag and drop the downloaded .scr file directly onto the AutoCAD drawing canvas, or type SCRIPT in the command bar and select the file.',
    code: 'Command: SCRIPT',
    icon: Terminal,
  },
  {
    step: 'Step 04',
    title: 'Toggle LWT & LTSCALE / REGEN',
    description:
      'Enable LWT (Lineweight) on the bottom status bar to inspect thick visible edges vs thin projectors. Run LTSCALE and REGEN if dashed lines look solid.',
    code: 'LTSCALE -> 10 | REGEN',
    icon: SlidersHorizontal,
  },
] as const;

const AUTOCAD_COMMAND_TAGS = [
  'OSMODE 0 (Auto-disabled)',
  'INSUNITS 4 (Millimeters)',
  'LWT ON (Lineweight)',
  'LTSCALE 10 + REGEN',
  'ZOOM E (Auto-fit view)',
  'OSMODE 4133 (Restored)',
] as const;

const PERMITTED_TAGS = [
  'Personal Exam Prep',
  'Classroom Study Only',
  'Local AutoCAD Execution',
  'Free Student Downloads',
] as const;

const PROHIBITED_TAGS = [
  'No Website Cloning',
  'No Mirroring / Re-hosting',
  'No Commercial Resale',
  'No Stripping Attribution',
] as const;

function IsometricCadGraphic() {
  return (
    <svg
      viewBox="0 0 320 220"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      className="mx-auto w-full max-w-[300px] drop-shadow-[0_14px_24px_rgba(40,84,120,0.16)]"
      aria-hidden="true"
    >
      {/* Subtle Isometric Base Grid */}
      <path d="M160 30 L270 92 L160 154 L50 92 Z" fill="#FFFFFF" fillOpacity="0.65" stroke="#CDE5D7" strokeWidth="1.5" />
      {/* Isometric Cube Wireframe-to-3D */}
      <path d="M160 56 L220 90 L160 124 L100 90 Z" fill="#4E8DBB" fillOpacity="0.22" stroke="#34698E" strokeWidth="2" />
      <path d="M100 90 L100 152 L160 186 L160 124 Z" fill="#34698E" fillOpacity="0.88" stroke="#285478" strokeWidth="2" />
      <path d="M220 90 L220 152 L160 186 L160 124 Z" fill="#4E8DBB" fillOpacity="0.72" stroke="#285478" strokeWidth="2" />
      {/* Hidden Construction Lines */}
      <path d="M160 56 L160 124 M100 152 L160 118 L220 152" stroke="#FFFFFF" strokeOpacity="0.5" strokeWidth="1.2" strokeDasharray="4 4" />
      {/* Isometric Axes */}
      <path d="M160 186 L160 206 M220 152 L248 168 M100 152 L72 168" stroke="#285478" strokeWidth="1.6" strokeLinecap="round" />
      {/* Accent Nodes */}
      <circle cx="160" cy="56" r="5" fill="#6EE7B7" stroke="#285478" strokeWidth="2" />
      <circle cx="220" cy="90" r="5" fill="#8B5CF6" stroke="#FFFFFF" strokeWidth="2" />
      <circle cx="100" cy="90" r="5" fill="#F87171" stroke="#FFFFFF" strokeWidth="2" />
      <circle cx="160" cy="124" r="5" fill="#FFFFFF" stroke="#285478" strokeWidth="2" />
      {/* 30 deg badge */}
      <rect x="226" y="34" width="64" height="24" rx="12" fill="#34698E" />
      <text x="258" y="50" textAnchor="middle" fill="#FFFFFF" fontSize="11" fontFamily="JetBrains Mono, monospace" fontWeight="600">
        30° / 150°
      </text>
    </svg>
  );
}

export function App() {
  const [activePage, setActivePage] = useState<'portal' | 'copyright'>('portal');
  const [tutorialOpen, setTutorialOpen] = useState(false);
  const [copiedId, setCopiedId] = useState<string | null>(null);
  const [selectedChapterId, setSelectedChapterId] = useState<string>(chapters[0]?.id ?? '');
  const [searchQuery, setSearchQuery] = useState('');
  const explorerRef = useRef<HTMLElement | null>(null);

  const selectedChapter: ChapterData | undefined = useMemo(
    () => chapters.find((ch) => ch.id === selectedChapterId) ?? chapters[0],
    [selectedChapterId],
  );

  const filteredFiles = useMemo(() => {
    if (!selectedChapter) return [];
    const q = searchQuery.trim().toLowerCase();
    if (!q) return selectedChapter.files;
    return selectedChapter.files.filter(
      (f) =>
        f.id.toLowerCase().includes(q) ||
        f.name.toLowerCase().includes(q) ||
        f.logic.toLowerCase().includes(q) ||
        f.values.toLowerCase().includes(q),
    );
  }, [selectedChapter, searchQuery]);

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        setSearchQuery('');
        setTutorialOpen(false);
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, []);

  const openChapterExplorer = (chapterId: string) => {
    setSelectedChapterId(chapterId);
    setSearchQuery('');
    explorerRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };

  const handleCopyScript = async (fileId: string, url: string) => {
    try {
      const res = await fetch(url);
      const text = await res.text();
      await navigator.clipboard.writeText(text);
      setCopiedId(fileId);
      window.setTimeout(() => setCopiedId((prev) => (prev === fileId ? null : prev)), 2000);
    } catch {
      // Fallback: open in new tab if clipboard is blocked
      window.open(url, '_blank', 'noopener,noreferrer');
    }
  };

  return (
    <div className="relative min-h-screen overflow-x-hidden text-[#23333D]">
      {/* Minimalist Floating Translucent Navigation Bar */}
      <header className="sticky top-0 z-30 border-b border-[#CDE5D7] bg-[#EEF9F2]/80 backdrop-blur-md">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-3.5 sm:px-6 lg:px-8">
          <button
            type="button"
            onClick={() => {
              setActivePage('portal');
              window.scrollTo({ top: 0, behavior: 'smooth' });
            }}
            className="flex cursor-pointer items-center gap-3 text-left"
          >
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#34698E] text-white shadow-sm">
              <Layers className="h-5 w-5" />
            </div>
            <div>
              <span className="block text-sm font-bold tracking-tight text-[#23333D]">
                EG Exam Portal
              </span>
              <span className="block text-[11px] font-medium text-[#4F6470]">
                AutoCAD Script Library
              </span>
            </div>
          </button>

          <nav className="hidden items-center gap-7 text-sm font-semibold text-[#4F6470] md:flex">
            <a
              href="#chapters"
              onClick={() => setActivePage('portal')}
              className={`transition hover:text-[#23333D] ${activePage === 'portal' ? 'text-[#23333D]' : ''}`}
            >
              Chapters
            </a>
            <a
              href="#explorer"
              onClick={() => setActivePage('portal')}
              className="transition hover:text-[#23333D]"
            >
              File Explorer
            </a>
            <a
              href="#usage"
              onClick={() => setActivePage('portal')}
              className="transition hover:text-[#23333D]"
            >
              AutoCAD Guide
            </a>
            <button
              type="button"
              onClick={() => {
                setActivePage('copyright');
                window.scrollTo({ top: 0, behavior: 'smooth' });
              }}
              className={`inline-flex cursor-pointer items-center gap-1.5 transition hover:text-[#23333D] ${
                activePage === 'copyright' ? 'text-[#34698E]' : ''
              }`}
            >
              <ShieldCheck className="h-4 w-4" />
              <span>Copyright</span>
            </button>
          </nav>

          <div className="flex items-center gap-2.5">
            <button
              type="button"
              onClick={() => setTutorialOpen(true)}
              className="surface-secondary tactile-card inline-flex min-h-[42px] cursor-pointer items-center gap-2 rounded-full px-4 py-2 text-xs font-bold text-[#23333D] sm:text-sm"
            >
              <span className="flex h-5 w-5 items-center justify-center rounded-full bg-[#34698E] text-white">
                <Play className="ml-0.5 h-2.5 w-2.5 fill-current" />
              </span>
              <span>Tutorial</span>
            </button>

            <a
              href={MASTER_ZIP_URL}
              download="ALL_36_EG_AutoCAD_Scripts.zip"
              className="tactile-pill inline-flex min-h-[42px] items-center gap-2 rounded-full px-4 py-2 text-xs font-semibold sm:text-sm"
            >
              <Download className="h-4 w-4" />
              <span className="hidden sm:inline">Download All {TOTAL_SCRIPTS} (.zip)</span>
              <span className="sm:hidden">All (.zip)</span>
            </a>
          </div>
        </div>
      </header>

      {activePage === 'copyright' ? (
        <main className="relative z-10 mx-auto max-w-5xl px-4 py-16 sm:px-6 lg:px-8 lg:py-20">
          <div className="mb-8 flex flex-wrap items-center justify-between gap-3">
            <button
              type="button"
              onClick={() => {
                setActivePage('portal');
                window.scrollTo({ top: 0, behavior: 'smooth' });
              }}
              className="surface-secondary tactile-card inline-flex min-h-[44px] cursor-pointer items-center gap-2 rounded-full px-5 py-2 text-xs font-bold text-[#23333D]"
            >
              <span>← Back to Exam Portal</span>
            </button>
            <span className="inline-flex items-center gap-2 rounded-full bg-[#34698E] px-4 py-1.5 text-xs font-semibold text-white">
              <span className="h-2 w-2 rounded-full bg-[#6EE7B7]" />
              <span>Protected Intellectual Property</span>
            </span>
          </div>

          <section className="surface-secondary rounded-[24px] p-6 sm:p-10">
            <div className="flex flex-col gap-4 border-b border-[#CDE5D7] pb-7 sm:flex-row sm:items-center">
              <div className="flex h-14 w-14 shrink-0 items-center justify-center rounded-2xl bg-[#34698E] text-white shadow-md">
                <ShieldCheck className="h-7 w-7" />
              </div>
              <div>
                <h1 className="heading-gradient text-3xl sm:text-4xl">
                  Copyright &amp; Intellectual Property
                </h1>
                <p className="mt-1 text-sm font-medium text-[#4F6470]">
                  © {new Date().getFullYear()} Ajay · Engineering Graphics Exam Portal · All Rights Reserved
                </p>
              </div>
            </div>

            <div className="mt-8 grid grid-cols-1 gap-5 md:grid-cols-2">
              <div className="tactile-card rounded-[20px] bg-[#34698E] p-6 text-white">
                <span className="inline-flex items-center gap-1.5 rounded-full bg-white/15 px-3 py-1 text-xs font-semibold">
                  <Lock className="h-3.5 w-3.5 text-[#6EE7B7]" />
                  <span>Ownership &amp; Exclusive Rights</span>
                </span>
                <p className="mt-4 text-sm leading-relaxed text-white/90">
                  All website source code, visual design, interactive components, geometric solvers,
                  verification tables, and all 36 AutoCAD (<code className="rounded bg-white/15 px-1.5 py-0.5 font-mono text-xs">.scr</code>)
                  scripts are the exclusive intellectual property of <strong>Ajay</strong>.
                </p>
              </div>

              <div className="tactile-card rounded-[20px] bg-[#34698E] p-6 text-white">
                <span className="inline-flex items-center gap-1.5 rounded-full bg-white/15 px-3 py-1 text-xs font-semibold">
                  <ShieldAlert className="h-3.5 w-3.5 text-[#F87171]" />
                  <span>Enforcement &amp; Takedown</span>
                </span>
                <p className="mt-4 text-sm leading-relaxed text-white/90">
                  Unauthorized cloning, mirroring, scraping, or commercial re-uploading of this site
                  or its script library violates copyright law and may result in immediate DMCA
                  takedown requests.
                </p>
              </div>
            </div>

            <div className="mt-8 grid grid-cols-1 gap-6 md:grid-cols-2">
              <div>
                <span className="inline-flex items-center gap-2 rounded-full bg-[#34698E] px-4 py-1.5 text-xs font-bold text-white">
                  <CheckCircle2 className="h-3.5 w-3.5 text-[#6EE7B7]" />
                  <span>Permitted Academic Use</span>
                </span>
                <div className="mt-4 grid grid-cols-1 gap-2.5 sm:grid-cols-2">
                  {PERMITTED_TAGS.map((tag) => (
                    <div
                      key={tag}
                      className="rounded-full bg-[#34698E] px-3.5 py-2 text-center text-xs font-semibold text-white"
                    >
                      {tag}
                    </div>
                  ))}
                </div>
              </div>

              <div>
                <span className="inline-flex items-center gap-2 rounded-full bg-[#34698E] px-4 py-1.5 text-xs font-bold text-white">
                  <ShieldAlert className="h-3.5 w-3.5 text-[#F87171]" />
                  <span>Strictly Prohibited</span>
                </span>
                <div className="mt-4 grid grid-cols-1 gap-2.5 sm:grid-cols-2">
                  {PROHIBITED_TAGS.map((tag) => (
                    <div
                      key={tag}
                      className="rounded-full bg-[#34698E] px-3.5 py-2 text-center text-xs font-semibold text-white"
                    >
                      {tag}
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </section>
        </main>
      ) : (
        <main className="relative z-10 mx-auto max-w-7xl px-4 pb-24 sm:px-6 lg:px-8">
          {/* 1. Asymmetric 2-Column Hero Floating Directly on the Drafting Grid */}
          <section className="py-16 md:py-20 lg:py-24">
            <div className="grid grid-cols-1 items-center gap-12 md:grid-cols-12">
              {/* Left 60% (7 cols) */}
              <div className="md:col-span-7">
                <div className="surface-secondary inline-flex items-center gap-2 rounded-full px-4 py-1.5 text-xs font-semibold text-[#23333D]">
                  <GraduationCap className="h-4 w-4 text-[#34698E]" />
                  <span>Engineering Graphics · Units III–V</span>
                  <span className="h-2 w-2 rounded-full bg-[#6EE7B7]" />
                </div>

                <h1 className="heading-gradient mt-5 text-4xl leading-[1.08] sm:text-5xl lg:text-6xl">
                  EG AutoCAD Exam Portal
                </h1>

                <p className="mt-5 max-w-2xl text-base leading-[1.6] text-[#4F6470] sm:text-lg">
                  One-click downloadable{' '}
                  <code className="rounded-full bg-[#34698E] px-2.5 py-0.5 font-mono text-xs font-semibold text-white">
                    .scr
                  </code>{' '}
                  scripts for AutoCAD (
                  <code className="rounded-full bg-[#CDE5D7]/60 px-2.5 py-0.5 font-mono text-xs font-semibold text-[#23333D]">
                    acadiso.dwt
                  </code>
                  ) covering Projections &amp; Sections of Solids, Development of Surfaces, Isometric
                  Projections, and 3D-to-2D Transformations.
                </p>

                <div className="mt-8 flex flex-wrap items-center gap-4">
                  <a
                    href={MASTER_ZIP_URL}
                    download="ALL_36_EG_AutoCAD_Scripts.zip"
                    className="tactile-pill inline-flex min-h-[48px] items-center gap-3 rounded-full py-2.5 pl-6 pr-3 text-sm font-bold sm:text-base"
                  >
                    <Archive className="h-4 w-4" />
                    <span>Download All {TOTAL_SCRIPTS} Scripts (.zip)</span>
                    <span className="flex h-8 w-8 items-center justify-center rounded-full bg-white/20">
                      <ArrowRight className="h-4 w-4" />
                    </span>
                  </a>

                  <a
                    href="#usage"
                    className="surface-secondary tactile-card inline-flex min-h-[48px] items-center gap-2 rounded-full px-6 py-2.5 text-sm font-semibold text-[#23333D] sm:text-base"
                  >
                    <BookOpen className="h-4 w-4 text-[#34698E]" />
                    <span>How to Run in AutoCAD</span>
                  </a>
                </div>

                {/* Compact 2-column grid of dark-blue pill tags */}
                <div className="mt-8 grid max-w-lg grid-cols-1 gap-2.5 sm:grid-cols-2">
                  {HERO_PILLS.map((pill) => (
                    <div
                      key={pill}
                      className="inline-flex items-center gap-2 rounded-full bg-[#34698E] px-4 py-2 text-xs font-semibold text-white shadow-sm"
                    >
                      <span className="h-2 w-2 shrink-0 rounded-full bg-[#6EE7B7]" />
                      <span>{pill}</span>
                    </div>
                  ))}
                </div>
              </div>

              {/* Right 40% (5 cols): Isometric CAD Graphic + Solid Slate-Blue Metrics Card */}
              <div className="flex flex-col gap-5 md:col-span-5">
                <IsometricCadGraphic />

                <div className="tactile-card rounded-[24px] bg-[#34698E] p-6 text-white">
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-bold uppercase tracking-wider text-white/80">
                      Syllabus Coverage
                    </span>
                    <span className="rounded-full bg-white/15 px-2.5 py-0.5 font-mono text-[11px] font-semibold text-[#6EE7B7]">
                      {TOTAL_SCRIPTS} FILES
                    </span>
                  </div>

                  <div className="mt-4 space-y-2.5">
                    {chapters.map((ch) => {
                      const pct = Math.round((ch.files.length / 8) * 100);
                      return (
                        <div key={ch.id} className="space-y-1">
                          <div className="flex items-center justify-between text-xs">
                            <span className="truncate pr-2 font-medium text-white/95">{ch.title}</span>
                            <span className="shrink-0 font-mono text-[11px] text-white/80">
                              {ch.files.length} scripts
                            </span>
                          </div>
                          <div className="h-2 w-full overflow-hidden rounded-full bg-white/15">
                            <div
                              className="h-full rounded-full bg-white"
                              style={{ width: `${pct}%` }}
                            />
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </div>
              </div>
            </div>
          </section>

          {/* 2. Chapter Folders Grid */}
          <section id="chapters" className="scroll-mt-24 py-20">
            <div className="mb-10 flex flex-col justify-between gap-3 sm:flex-row sm:items-end">
              <div>
                <h2 className="heading-gradient text-3xl sm:text-4xl">
                  Chapter Folders
                </h2>
                <p className="mt-2 text-sm leading-[1.6] text-[#4F6470]">
                  Click any folder to fan out its scripts, or click a folder to open all questions in the explorer below.
                </p>
              </div>
              <span className="inline-flex items-center gap-2 self-start rounded-full bg-[#34698E] px-4 py-1.5 text-xs font-semibold text-white sm:self-auto">
                <span className="h-2 w-2 rounded-full bg-[#8B5CF6]" />
                <span>5 Chapters · {TOTAL_SCRIPTS} Files</span>
              </span>
            </div>

            <div className="grid grid-cols-1 gap-8 md:grid-cols-2 lg:grid-cols-3">
              {chapters.map((chapter) => {
                const isSelected = chapter.id === selectedChapter?.id;
                const pocketFiles: FolderFile[] = chapter.files.map((file) => ({
                  id: file.id,
                  name: file.name,
                  href: file.url,
                  download: file.name,
                  meta: file.id,
                }));

                return (
                  <div key={chapter.id} className="w-full min-w-0">
                    <GlassFolder
                      title={chapter.title}
                      subtitle={chapter.subtitle}
                      badge={chapter.unit}
                      artPreset={chapter.artPreset}
                      files={pocketFiles}
                      maxVisibleFiles={4}
                      action="more"
                      selected={isSelected}
                      onClick={() => openChapterExplorer(chapter.id)}
                      onActionClick={() => openChapterExplorer(chapter.id)}
                    />
                  </div>
                );
              })}
            </div>
          </section>

          {/* 3. Interactive Chapter File Explorer */}
          {selectedChapter ? (
            <section
              id="explorer"
              ref={explorerRef}
              className="surface-secondary my-10 scroll-mt-24 rounded-[24px] p-6 sm:p-9"
            >
              {/* Chapter Switcher Pills */}
              <div className="mb-7 flex flex-wrap gap-2.5">
                {chapters.map((ch) => {
                  const active = ch.id === selectedChapter.id;
                  return (
                    <button
                      key={ch.id}
                      type="button"
                      onClick={() => {
                        setSelectedChapterId(ch.id);
                        setSearchQuery('');
                      }}
                      className={`inline-flex min-h-[40px] cursor-pointer items-center gap-2 rounded-full px-4 py-2 text-xs font-bold transition ${
                        active
                          ? 'bg-[#34698E] text-white shadow-sm'
                          : 'border border-[#CDE5D7] bg-white/80 text-[#4F6470] hover:border-[#34698E]/40 hover:text-[#23333D]'
                      }`}
                    >
                      <span>{ch.title}</span>
                      <span
                        className={`rounded-full px-2 py-0.5 font-mono text-[10px] ${
                          active ? 'bg-white/20 text-white' : 'bg-[#EEF9F2] text-[#34698E]'
                        }`}
                      >
                        {ch.files.length}
                      </span>
                    </button>
                  );
                })}
              </div>

              {/* Explorer Header */}
              <div className="flex flex-col justify-between gap-4 border-b border-[#CDE5D7] pb-6 lg:flex-row lg:items-center">
                <div>
                  <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#34698E]">
                    <FolderOpen className="h-4 w-4" />
                    <span>{selectedChapter.unit}</span>
                  </div>
                  <h2 className="heading-gradient mt-1.5 text-2xl sm:text-3xl">
                    {selectedChapter.title}
                  </h2>
                  <p className="mt-1 text-sm text-[#4F6470]">
                    {selectedChapter.files.length} AutoCAD scripts with construction logic and calculated exam values.
                  </p>
                </div>

                <div className="flex flex-col gap-3 sm:flex-row sm:items-center">
                  <div className="relative">
                    <Search className="pointer-events-none absolute left-3.5 top-1/2 h-4 w-4 -translate-y-1/2 text-[#4F6470]" />
                    <input
                      type="search"
                      value={searchQuery}
                      onChange={(e) => setSearchQuery(e.target.value)}
                      placeholder="Filter Q#, name, or logic..."
                      aria-label="Filter scripts in selected chapter"
                      className="min-h-[44px] w-full rounded-full border border-[#CDE5D7] bg-white py-2.5 pl-10 pr-4 text-sm text-[#23333D] placeholder:text-[#4F6470]/70 focus:border-[#34698E] focus:outline-none sm:w-64"
                    />
                  </div>

                  <a
                    href={selectedChapter.zipUrl}
                    download={selectedChapter.zipName}
                    className="tactile-pill inline-flex min-h-[44px] items-center justify-center gap-2 rounded-full px-5 py-2.5 text-sm font-semibold"
                  >
                    <Archive className="h-4 w-4" />
                    <span>Download Chapter (.zip)</span>
                  </a>
                </div>
              </div>

              {/* File Cards */}
              {filteredFiles.length > 0 ? (
                <div className="mt-6 grid grid-cols-1 gap-4 lg:grid-cols-2">
                  {filteredFiles.map((file) => (
                    <article
                      key={file.id}
                      className="tactile-card flex flex-col justify-between rounded-[20px] border border-[#CDE5D7] bg-white/90 p-5"
                    >
                      <div>
                        <div className="flex items-start justify-between gap-3">
                          <div className="flex min-w-0 items-center gap-2.5">
                            <span className="inline-flex shrink-0 items-center rounded-full bg-[#34698E] px-2.5 py-0.5 font-mono text-xs font-bold text-white">
                              {file.id}
                            </span>
                            <h3 className="truncate font-mono text-sm font-semibold text-[#23333D]">
                              {file.name}
                            </h3>
                          </div>

                          <div className="flex shrink-0 items-center gap-1.5">
                            <button
                              type="button"
                              onClick={() => handleCopyScript(file.id, file.url)}
                              title="Copy script text (bypasses Windows save-permission errors)"
                              className="surface-secondary inline-flex min-h-[36px] cursor-pointer items-center gap-1.5 rounded-full px-3 py-1.5 text-xs font-semibold text-[#23333D] transition hover:border-[#34698E]"
                            >
                              {copiedId === file.id ? (
                                <>
                                  <Check className="h-3.5 w-3.5 text-emerald-600" />
                                  <span>Copied</span>
                                </>
                              ) : (
                                <>
                                  <Copy className="h-3.5 w-3.5 text-[#34698E]" />
                                  <span>Copy</span>
                                </>
                              )}
                            </button>

                            <a
                              href={file.url}
                              download={file.name}
                              className="tactile-pill inline-flex min-h-[36px] items-center gap-1.5 rounded-full px-3.5 py-1.5 text-xs font-semibold"
                            >
                              <Download className="h-3.5 w-3.5" />
                              <span>.scr</span>
                            </a>
                          </div>
                        </div>

                        <div className="mt-4 space-y-2.5 text-xs leading-[1.6]">
                          <div className="rounded-xl border border-[#CDE5D7]/80 bg-[#EEF9F2]/60 p-3">
                            <span className="mb-1 block text-[10px] font-bold uppercase tracking-wider text-[#4F6470]">
                              Construction Logic
                            </span>
                            <p className="text-[#23333D]">{file.logic}</p>
                          </div>

                          <div className="rounded-xl border border-[#CDE5D7]/80 bg-[#EEF9F2]/60 p-3">
                            <span className="mb-1 block text-[10px] font-bold uppercase tracking-wider text-[#4F6470]">
                              Calculated Values
                            </span>
                            <p className="font-mono text-[11px] font-semibold text-[#285478]">
                              {file.values}
                            </p>
                          </div>
                        </div>
                      </div>
                    </article>
                  ))}
                </div>
              ) : (
                <div className="mt-8 rounded-2xl border border-dashed border-[#CDE5D7] py-12 text-center">
                  <p className="text-sm text-[#4F6470]">
                    No scripts matched &ldquo;{searchQuery}&rdquo; in {selectedChapter.title}.
                  </p>
                  <button
                    type="button"
                    onClick={() => setSearchQuery('')}
                    className="mt-3 text-xs font-bold text-[#34698E] hover:underline"
                  >
                    Clear filter
                  </button>
                </div>
              )}
            </section>
          ) : null}

          {/* 4. #usage Section: 2-Column Grid of Solid Slate-Blue Cards + 2-Column Pill Grid */}
          <section id="usage" className="scroll-mt-24 py-20">
            <div className="mb-10 flex flex-col justify-between gap-3 sm:flex-row sm:items-end">
              <div>
                <h2 className="heading-gradient text-3xl sm:text-4xl">
                  How to Run Scripts in AutoCAD
                </h2>
                <p className="mt-2 text-sm leading-[1.6] text-[#4F6470]">
                  Follow these four steps to draw any projection, section, development, or isometric view cleanly in AutoCAD.
                </p>
              </div>
              <span className="inline-flex items-center gap-2 self-start rounded-full bg-[#34698E] px-4 py-1.5 text-xs font-semibold text-white sm:self-auto">
                <span className="h-2 w-2 rounded-full bg-[#6EE7B7]" />
                <span>Drag &amp; Drop Ready</span>
              </span>
            </div>

            <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
              {AUTOCAD_STEPS.map((item) => {
                const Icon = item.icon;
                return (
                  <div
                    key={item.step}
                    className="tactile-card flex flex-col justify-between rounded-[20px] bg-[#34698E] p-6 text-white"
                  >
                    <div>
                      <div className="flex items-center justify-between">
                        <span className="inline-flex items-center gap-2 rounded-full bg-white/15 px-3.5 py-1 font-mono text-xs font-semibold text-white">
                          <Icon className="h-3.5 w-3.5 text-[#6EE7B7]" />
                          <span>{item.step}</span>
                        </span>
                        <span className="h-2.5 w-2.5 rounded-full bg-[#6EE7B7]" />
                      </div>

                      <h3 className="mt-4 text-lg font-bold text-white">
                        {item.title}
                      </h3>
                      <p className="mt-2 text-sm leading-[1.6] text-white/85">
                        {item.description}
                      </p>
                    </div>

                    <div className="mt-5 inline-flex items-center self-start rounded-full bg-[#26506E] px-4 py-1.5 font-mono text-xs font-medium text-[#EEF9F2]">
                      {item.code}
                    </div>
                  </div>
                );
              })}
            </div>

            {/* Windows Permission Error Fix Callout */}
            <div className="surface-secondary mt-8 rounded-[20px] border-l-4 border-l-[#34698E] p-6">
              <div className="flex flex-col gap-3 sm:flex-row sm:items-start sm:justify-between">
                <div>
                  <span className="inline-flex items-center gap-1.5 rounded-full bg-[#34698E] px-3 py-1 text-xs font-bold text-white">
                    <ShieldAlert className="h-3.5 w-3.5 text-[#F87171]" />
                    <span>Seeing &ldquo;You do not have permission to save to this location&rdquo;?</span>
                  </span>
                  <p className="mt-3 text-sm leading-[1.6] text-[#23333D]">
                    Windows blocks saving files directly into{' '}
                    <code className="rounded bg-[#34698E]/10 px-1.5 py-0.5 font-mono text-xs font-semibold text-[#285478]">
                      C:\
                    </code>{' '}
                    or{' '}
                    <code className="rounded bg-[#34698E]/10 px-1.5 py-0.5 font-mono text-xs font-semibold text-[#285478]">
                      C:\Program Files\Autodesk\...
                    </code>{' '}
                    and sometimes flags <code className="font-mono text-xs font-semibold">.scr</code>{' '}
                    downloads. To fix it immediately:
                  </p>
                  <ul className="mt-2.5 list-disc space-y-1 pl-5 text-xs leading-[1.6] text-[#4F6470]">
                    <li>
                      <strong>Save to Downloads or Documents:</strong> Always choose{' '}
                      <code className="font-mono font-semibold text-[#23333D]">Downloads</code> or{' '}
                      <code className="font-mono font-semibold text-[#23333D]">Documents\EG_Scripts</code>{' '}
                      in the Save dialog — never <code className="font-mono">C:\</code> or{' '}
                      <code className="font-mono">Program Files</code>.
                    </li>
                    <li>
                      <strong>Use the .zip Bundle:</strong> Download the{' '}
                      <code className="font-mono font-semibold text-[#23333D]">.zip</code> archive instead
                      of individual <code className="font-mono">.scr</code> files, then right-click →{' '}
                      <strong>Extract All</strong> into <code className="font-mono">Documents</code>.
                    </li>
                    <li>
                      <strong>Or Click &ldquo;Copy&rdquo;:</strong> Use the <strong>Copy</strong> button
                      on any question card above and paste directly into AutoCAD&rsquo;s command bar.
                    </li>
                  </ul>
                </div>
              </div>
            </div>

            {/* Compact 2-Column Grid of Dark-Blue Pill Tags for AutoCAD Rules */}
            <div className="surface-secondary mt-8 rounded-[20px] p-6">
              <div className="mb-4 flex items-center justify-between">
                <span className="text-xs font-bold uppercase tracking-wider text-[#23333D]">
                  Built-In Script Safeguards &amp; Drafting Commands
                </span>
                <span className="rounded-full bg-[#34698E] px-3 py-0.5 font-mono text-[11px] font-semibold text-white">
                  AUTO-CONFIGURED
                </span>
              </div>
              <div className="grid grid-cols-1 gap-2.5 sm:grid-cols-2 md:grid-cols-3">
                {AUTOCAD_COMMAND_TAGS.map((cmd) => (
                  <div
                    key={cmd}
                    className="inline-flex items-center gap-2 rounded-full bg-[#34698E] px-4 py-2 font-mono text-xs font-medium text-white"
                  >
                    <span className="h-2 w-2 shrink-0 rounded-full bg-[#6EE7B7]" />
                    <span className="truncate">{cmd}</span>
                  </div>
                ))}
              </div>
            </div>
          </section>
        </main>
      )}

      <footer className="border-t border-[#CDE5D7] bg-[#EEF9F2]/85 py-8 text-xs text-[#4F6470] backdrop-blur-md">
        <div className="mx-auto flex max-w-7xl flex-col items-center justify-between gap-3 px-4 sm:flex-row sm:px-6 lg:px-8">
          <span>
            © {new Date().getFullYear()} Ajay · Engineering Graphics Exam Portal · {chapters.length}{' '}
            Chapters · {TOTAL_SCRIPTS} AutoCAD{' '}
            <code className="rounded bg-[#34698E] px-1.5 py-0.5 font-mono text-[11px] text-white">.scr</code>{' '}
            Scripts · All Rights Reserved
          </span>
          <button
            type="button"
            onClick={() => {
              setActivePage('copyright');
              window.scrollTo({ top: 0, behavior: 'smooth' });
            }}
            className="tactile-pill inline-flex min-h-[36px] cursor-pointer items-center gap-1.5 rounded-full px-4 py-1.5 text-xs font-semibold"
          >
            <ShieldCheck className="h-3.5 w-3.5" />
            <span>Full Copyright &amp; Terms</span>
          </button>
        </div>
      </footer>

      {/* Tutorial Video Modal */}
      {tutorialOpen ? (
        <div
          role="dialog"
          aria-modal="true"
          aria-label="AutoCAD Tutorial Video"
          onClick={() => setTutorialOpen(false)}
          className="fixed inset-0 z-50 flex items-center justify-center bg-[#14222c]/75 p-4 backdrop-blur-sm"
        >
          <div
            onClick={(e) => e.stopPropagation()}
            className="w-full max-w-4xl overflow-hidden rounded-[24px] border border-[#CDE5D7] bg-[#EEF9F2] p-4 shadow-2xl sm:p-6"
          >
            <div className="mb-4 flex items-center justify-between gap-3">
              <div className="flex items-center gap-3">
                <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-[#34698E] text-white">
                  <Play className="ml-0.5 h-4 w-4 fill-current" />
                </div>
                <div>
                  <h2 className="text-base font-bold text-[#23333D] sm:text-lg">
                    AutoCAD Quick-Start Tutorial
                  </h2>
                  <p className="text-xs text-[#4F6470]">
                    Download a .scr file and drag &amp; drop it directly onto your AutoCAD canvas
                  </p>
                </div>
              </div>

              <button
                type="button"
                onClick={() => setTutorialOpen(false)}
                aria-label="Close tutorial video"
                className="inline-flex h-9 w-9 cursor-pointer items-center justify-center rounded-full bg-[#34698E] text-white transition hover:bg-[#26506E]"
              >
                <X className="h-4 w-4" />
              </button>
            </div>

            <div className="overflow-hidden rounded-2xl border border-[#CDE5D7] bg-black shadow-inner">
              <video
                src="/videos/autocad-tutorial.mp4"
                controls
                autoPlay
                playsInline
                preload="auto"
                className="aspect-video w-full"
              />
            </div>
          </div>
        </div>
      ) : null}
    </div>
  );
}

export default App;
