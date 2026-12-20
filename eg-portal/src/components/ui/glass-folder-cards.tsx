import { useEffect, useId, useRef } from 'react';
import type { MouseEvent, ReactNode } from 'react';

export type ArtPreset = 'aurora' | 'ember' | 'dusk' | 'glacier' | 'verdant';
export type FolderAction = 'add' | 'more' | 'none';

export interface FolderFile {
  id?: string;
  name: string;
  href?: string;
  download?: string | boolean;
  meta?: string;
  icon?: ReactNode;
  onClick?: (e: MouseEvent<HTMLElement>) => void;
}

export interface GlassFolderProps {
  title: string;
  subtitle?: string;
  badge?: string | number;
  files?: FolderFile[];
  maxVisibleFiles?: number;
  artPreset?: ArtPreset;
  action?: FolderAction;
  onActionClick?: (e: MouseEvent<HTMLButtonElement>) => void;
  onClick?: () => void;
  selected?: boolean;
  className?: string;
  children?: ReactNode;
}

interface PresetPalette {
  base: [string, string];
  blobs: Array<{
    x: number;
    y: number;
    r: number;
    color: string;
  }>;
  accent: string;
}

const ART_PRESETS: Record<ArtPreset, PresetPalette> = {
  aurora: {
    base: ['#285478', '#34698E'],
    blobs: [
      { x: 0.2, y: 0.25, r: 0.65, color: 'rgba(110, 231, 183, 0.42)' },
      { x: 0.8, y: 0.35, r: 0.6, color: 'rgba(78, 141, 187, 0.55)' },
      { x: 0.5, y: 0.85, r: 0.7, color: 'rgba(139, 92, 246, 0.35)' },
    ],
    accent: '#6EE7B7',
  },
  ember: {
    base: ['#2D5A7B', '#3A7096'],
    blobs: [
      { x: 0.25, y: 0.22, r: 0.65, color: 'rgba(248, 113, 113, 0.42)' },
      { x: 0.82, y: 0.3, r: 0.55, color: 'rgba(251, 146, 60, 0.38)' },
      { x: 0.5, y: 0.85, r: 0.7, color: 'rgba(78, 141, 187, 0.45)' },
    ],
    accent: '#F87171',
  },
  dusk: {
    base: ['#2B4C7E', '#3B6998'],
    blobs: [
      { x: 0.22, y: 0.28, r: 0.62, color: 'rgba(139, 92, 246, 0.45)' },
      { x: 0.78, y: 0.25, r: 0.58, color: 'rgba(96, 165, 250, 0.45)' },
      { x: 0.5, y: 0.88, r: 0.68, color: 'rgba(110, 231, 183, 0.3)' },
    ],
    accent: '#8B5CF6',
  },
  glacier: {
    base: ['#26506E', '#4E8DBB'],
    blobs: [
      { x: 0.2, y: 0.25, r: 0.65, color: 'rgba(125, 211, 252, 0.48)' },
      { x: 0.82, y: 0.32, r: 0.6, color: 'rgba(186, 230, 253, 0.42)' },
      { x: 0.5, y: 0.85, r: 0.68, color: 'rgba(110, 231, 183, 0.35)' },
    ],
    accent: '#7DD3FC',
  },
  verdant: {
    base: ['#235368', '#2E6F7E'],
    blobs: [
      { x: 0.24, y: 0.26, r: 0.62, color: 'rgba(110, 231, 183, 0.48)' },
      { x: 0.8, y: 0.3, r: 0.58, color: 'rgba(52, 211, 153, 0.4)' },
      { x: 0.48, y: 0.86, r: 0.68, color: 'rgba(78, 141, 187, 0.45)' },
    ],
    accent: '#6EE7B7',
  },
};

interface ArtCanvasProps {
  preset: ArtPreset;
  className?: string;
}

export function ArtCanvas({ preset, className }: ArtCanvasProps) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const palette = ART_PRESETS[preset] ?? ART_PRESETS.aurora;
    const width = 420;
    const height = 280;
    const dpr = typeof window !== 'undefined' ? Math.min(window.devicePixelRatio || 1, 2) : 1;

    canvas.width = width * dpr;
    canvas.height = height * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    const bgGrad = ctx.createLinearGradient(0, 0, width, height);
    bgGrad.addColorStop(0, palette.base[0]);
    bgGrad.addColorStop(1, palette.base[1]);
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, width, height);

    for (const blob of palette.blobs) {
      const cx = blob.x * width;
      const cy = blob.y * height;
      const radius = blob.r * Math.max(width, height);
      const grad = ctx.createRadialGradient(cx, cy, 0, cx, cy, radius);
      grad.addColorStop(0, blob.color);
      grad.addColorStop(1, 'rgba(0, 0, 0, 0)');
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, width, height);
    }

    // Subtle CAD-inspired grid lines in the upper art strip
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.05)';
    ctx.lineWidth = 1;
    const step = 28;
    for (let x = step; x < width; x += step) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, height);
      ctx.stroke();
    }
    for (let y = step; y < height; y += step) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(width, y);
      ctx.stroke();
    }
  }, [preset]);

  return (
    <canvas
      ref={canvasRef}
      aria-hidden="true"
      className={className}
      style={{
        position: 'absolute',
        inset: 0,
        width: '100%',
        height: '100%',
        display: 'block',
        pointerEvents: 'none',
      }}
    />
  );
}

const GLASS_FOLDER_CSS = `
.gf-card {
  position: relative;
  display: flex;
  flex-direction: column;
  width: 100%;
  min-width: 0;
  border-radius: 22px;
  cursor: pointer;
  user-select: none;
  transition: transform 240ms cubic-bezier(0.22, 1, 0.36, 1),
    box-shadow 240ms cubic-bezier(0.22, 1, 0.36, 1);
  outline: none;
}

.gf-card:hover {
  transform: translateY(-4px);
}

.gf-card:focus-visible {
  box-shadow: 0 0 0 3px rgba(52, 105, 142, 0.45), 0 18px 36px -12px rgba(40, 84, 120, 0.25);
}

.gf-tab-row {
  display: flex;
  align-items: flex-end;
  padding-left: 14px;
  height: 26px;
  pointer-events: none;
}

.gf-tab {
  position: relative;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  height: 26px;
  padding: 0 14px;
  border-top-left-radius: 11px;
  border-top-right-radius: 11px;
  background: #285478;
  border: 1px solid rgba(40, 84, 120, 0.35);
  border-top-width: 2.5px;
  border-bottom: none;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: #ffffff;
  box-shadow: 0 -4px 12px -4px rgba(40, 84, 120, 0.22);
}

.gf-shell {
  position: relative;
  width: 100%;
  min-width: 0;
  overflow: hidden;
  border-radius: 20px;
  border-top-left-radius: 14px;
  border: 1.5px solid #CDE5D7;
  background: #34698E;
  box-shadow:
    0 16px 36px -10px rgba(40, 84, 120, 0.24),
    inset 0 1px 0 rgba(255, 255, 255, 0.35);
  transition: border-color 220ms ease, box-shadow 220ms ease;
}

.gf-card:hover .gf-shell {
  border-color: #4E8DBB;
  box-shadow:
    0 22px 44px -12px rgba(40, 84, 120, 0.32),
    inset 0 1px 0 rgba(255, 255, 255, 0.45);
}

.gf-card[data-selected="true"] .gf-shell {
  border-color: #285478;
  box-shadow:
    0 0 0 2px rgba(78, 141, 187, 0.55),
    0 22px 46px -12px rgba(40, 84, 120, 0.34),
    inset 0 1px 0 rgba(255, 255, 255, 0.45);
}

.gf-art-stage {
  position: relative;
  height: 112px;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow: hidden;
}

.gf-header-row {
  position: relative;
  z-index: 2;
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 10px;
  min-width: 0;
}

.gf-title-group {
  flex: 1;
  min-width: 0;
  text-align: left;
}

.gf-title {
  margin: 0;
  font-size: 16px;
  font-weight: 700;
  line-height: 1.25;
  color: #ffffff;
  text-shadow: 0 1px 6px rgba(20, 42, 60, 0.45);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.gf-subtitle {
  margin: 3px 0 0;
  font-size: 12px;
  line-height: 1.35;
  color: rgba(255, 255, 255, 0.88);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.gf-action-btn {
  flex-shrink: 0;
  width: 30px;
  height: 30px;
  border-radius: 9999px;
  border: 1px solid rgba(255, 255, 255, 0.35);
  background: rgba(255, 255, 255, 0.16);
  color: #ffffff;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  transition: background-color 160ms ease, transform 160ms ease, border-color 160ms ease;
}

.gf-action-btn:hover {
  background: rgba(255, 255, 255, 0.28);
  border-color: rgba(255, 255, 255, 0.6);
  transform: scale(1.06);
}

.gf-pocket {
  position: relative;
  z-index: 2;
  width: 100%;
  min-width: 0;
  margin-top: -18px;
  padding: 12px;
  border-top-left-radius: 18px;
  border-top-right-radius: 18px;
  background: rgba(255, 255, 255, 0.94);
  border-top: 1px solid #CDE5D7;
  backdrop-filter: blur(18px) saturate(140%);
  -webkit-backdrop-filter: blur(18px) saturate(140%);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.9);
}

.gf-file-list {
  display: flex;
  flex-direction: column;
  gap: 6px;
  min-width: 0;
}

.gf-file-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  width: 100%;
  min-width: 0;
  padding: 7px 10px;
  border-radius: 10px;
  background: #EEF9F2;
  border: 1px solid #CDE5D7;
  color: #23333D;
  text-decoration: none;
  font-size: 12.5px;
  line-height: 1.25;
  transition: background-color 150ms ease, border-color 150ms ease, color 150ms ease, transform 150ms ease;
}

.gf-file-item:hover {
  background: #34698E;
  border-color: #34698E;
  color: #ffffff;
  transform: translateX(2px);
}

.gf-file-left {
  display: flex;
  align-items: center;
  gap: 8px;
  flex: 1;
  min-width: 0;
}

.gf-file-name {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-weight: 600;
}

.gf-file-meta {
  flex-shrink: 0;
  font-size: 10.5px;
  font-weight: 700;
  padding: 2px 7px;
  border-radius: 9999px;
  background: #34698E;
  color: #ffffff;
  transition: background-color 150ms ease, color 150ms ease;
}

.gf-file-item:hover .gf-file-meta {
  background: rgba(255, 255, 255, 0.22);
  color: #ffffff;
}

.gf-empty {
  padding: 14px 10px;
  text-align: center;
  font-size: 12px;
  color: #4F6470;
}
`;

function DefaultFileIcon() {
  return (
    <svg
      width="14"
      height="14"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      style={{ flexShrink: 0, opacity: 0.78 }}
    >
      <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
      <polyline points="14 2 14 8 20 8" />
    </svg>
  );
}

function ActionIcon({ action }: { action: Exclude<FolderAction, 'none'> }) {
  if (action === 'add') {
    return (
      <svg
        width="15"
        height="15"
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        strokeWidth="2.2"
        strokeLinecap="round"
        strokeLinejoin="round"
        aria-hidden="true"
      >
        <line x1="12" y1="5" x2="12" y2="19" />
        <line x1="5" y1="12" x2="19" y2="12" />
      </svg>
    );
  }

  return (
    <svg
      width="15"
      height="15"
      viewBox="0 0 24 24"
      fill="currentColor"
      aria-hidden="true"
    >
      <circle cx="5" cy="12" r="1.9" />
      <circle cx="12" cy="12" r="1.9" />
      <circle cx="19" cy="12" r="1.9" />
    </svg>
  );
}

export function GlassFolder({
  title,
  subtitle,
  badge,
  files = [],
  maxVisibleFiles = 4,
  artPreset = 'aurora',
  action = 'more',
  onActionClick,
  onClick,
  selected = false,
  className = '',
  children,
}: GlassFolderProps) {
  const titleId = useId();
  const visibleFiles = files.slice(0, maxVisibleFiles);
  const accentColor = (ART_PRESETS[artPreset] ?? ART_PRESETS.aurora).accent;

  const handleCardKeyDown = (e: React.KeyboardEvent<HTMLDivElement>) => {
    if (!onClick) return;
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      onClick();
    }
  };

  return (
    <>
      <style>{GLASS_FOLDER_CSS}</style>
      <div
        role={onClick ? 'button' : undefined}
        tabIndex={onClick ? 0 : undefined}
        aria-labelledby={titleId}
        aria-pressed={onClick ? selected : undefined}
        data-selected={selected ? 'true' : 'false'}
        className={`gf-card ${className}`.trim()}
        onClick={onClick}
        onKeyDown={handleCardKeyDown}
      >
        <div className="gf-tab-row">
          <div className="gf-tab" style={{ borderTopColor: accentColor }}>
            <span>{badge ?? `${files.length} ${files.length === 1 ? 'file' : 'files'}`}</span>
          </div>
        </div>

        <div className="gf-shell">
          <div className="gf-art-stage">
            <ArtCanvas preset={artPreset} />
            <div className="gf-header-row">
              <div className="gf-title-group">
                <h3 id={titleId} className="gf-title" title={title}>
                  {title}
                </h3>
                {subtitle ? (
                  <p className="gf-subtitle" title={subtitle}>
                    {subtitle}
                  </p>
                ) : null}
              </div>

              {action !== 'none' ? (
                <button
                  type="button"
                  className="gf-action-btn"
                  aria-label={action === 'add' ? `Add to ${title}` : `More options for ${title}`}
                  onClick={(e) => {
                    e.stopPropagation();
                    onActionClick?.(e);
                  }}
                >
                  <ActionIcon action={action} />
                </button>
              ) : null}
            </div>
          </div>

          <div className="gf-pocket">
            {children ? (
              children
            ) : visibleFiles.length > 0 ? (
              <div className="gf-file-list">
                {visibleFiles.map((file, index) => {
                  const key = file.id ?? `${file.name}-${index}`;
                  const downloadAttr =
                    file.download === true ? file.name : file.download || undefined;

                  if (file.href) {
                    return (
                      <a
                        key={key}
                        href={file.href}
                        download={downloadAttr}
                        className="gf-file-item"
                        onClick={(e) => {
                          e.stopPropagation();
                          file.onClick?.(e);
                        }}
                      >
                        <span className="gf-file-left">
                          {file.icon ?? <DefaultFileIcon />}
                          <span className="gf-file-name" title={file.name}>
                            {file.name}
                          </span>
                        </span>
                        {file.meta ? <span className="gf-file-meta">{file.meta}</span> : null}
                      </a>
                    );
                  }

                  return (
                    <div
                      key={key}
                      className="gf-file-item"
                      onClick={(e) => {
                        if (file.onClick) {
                          e.stopPropagation();
                          file.onClick(e);
                        }
                      }}
                    >
                      <span className="gf-file-left">
                        {file.icon ?? <DefaultFileIcon />}
                        <span className="gf-file-name" title={file.name}>
                          {file.name}
                        </span>
                      </span>
                      {file.meta ? <span className="gf-file-meta">{file.meta}</span> : null}
                    </div>
                  );
                })}
              </div>
            ) : (
              <div className="gf-empty">No files in folder</div>
            )}
          </div>
        </div>
      </div>
    </>
  );
}

export default GlassFolder;
