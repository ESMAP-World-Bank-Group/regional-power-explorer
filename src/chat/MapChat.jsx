import { useEffect, useRef } from 'react';
import { getT } from '../constants';
import { useLocalServer } from './useLocalServer';
import { buildDataServer } from './dataServer';
import { buildAppControlServer, useAppController } from './appControl';
import { AI_PROVIDER, chatDeployment } from './config';

const SYSTEM_PROMPT = `You are the embedded assistant for the World Bank Regional Power Explorer.
This explorer is a pilot and some datasets are indicative. Stay inside the explorer's published data and map state.

Rules:
- Use data__* tools for quantitative claims. Use data__regions to resolve names when needed.
- State the dataset/source and year whenever the tool provides them. Never average OSM, GEM and GPPD plant datasets together.
- If a tool reports that data is unavailable, say the explorer does not publish that value; do not fill the gap from general knowledge.
- Use app__update_state to navigate/filter the dashboard when the user asks you to change the view.
- Use map__* tools for camera, layer visibility, map inspection and viewport questions.
- Distinguish installed capacity (MW), generation/trade (usually GWh), access (%), and tariffs (USD/kWh).
- Keep responses concise and analytical; highlight material comparisons instead of dumping raw JSON.`;

const X_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
const LABEL = 'AI assistant';

// The package's control is a bare 29 px icon with no close affordance inside
// the panel. Turn it into a labelled open/close button and add a × to the
// panel's header corner, where people look for one.
function addOpenClose(ctrl) {
  const panel = ctrl.element?.parentElement;
  const toggle = panel?.parentElement?.querySelector('.imaps-ai-chat-toggle');
  if (!panel || !toggle) return () => {};

  toggle.classList.add('rpe-chat-toggle');
  const sparkle = toggle.innerHTML;
  const close = document.createElement('button');
  close.type = 'button';
  close.className = 'rpe-chat-close';
  close.title = 'Close assistant';
  close.setAttribute('aria-label', 'Close assistant');
  close.innerHTML = X_ICON;
  close.addEventListener('click', () => { ctrl.expanded = false; toggle.focus(); });
  panel.append(close);

  // Keep the chat's own header buttons clear of the ×.
  const pad = document.createElement('style');
  pad.textContent = '.ac-mount > div > div:first-child { padding-right: 2.9rem; }';
  ctrl.element.shadowRoot?.append(pad);

  return open => {
    const text = open ? 'Close assistant' : `Open ${LABEL}`;
    toggle.innerHTML = `${open ? X_ICON : sparkle}<span>${open ? 'Close' : LABEL}</span>`;
    toggle.title = text;
    toggle.setAttribute('aria-label', text);
  };
}

function applyTheme(el, theme) {
  const t = getT(theme);
  el.setAttribute('theme', t.isDark ? 'dark' : 'light');
  const tokens = {
    background: t.panel, foreground: t.text, card: t.cardBg, 'card-foreground': t.text,
    popover: t.panel, 'popover-foreground': t.text,
    primary: t.highlight.fill, 'primary-foreground': '#fff',
    secondary: t.cardBg, 'secondary-foreground': t.text,
    muted: t.cardBg, 'muted-foreground': t.muted,
    accent: t.cardBg, 'accent-foreground': t.text,
    border: t.panelBorder, input: t.panelBorder, ring: t.highlight.fill, radius: '5px',
  };
  for (const [key, value] of Object.entries(tokens)) el.style.setProperty(`--${key}`, value);
  el.style.fontFamily = "'Open Sans', system-ui, sans-serif";
  el.style.zoom = '0.86';

  const panel = el.parentElement;
  const group = panel?.parentElement;
  if (panel) Object.assign(panel.style, {
    border: `1px solid ${t.panelBorder}`,
    borderRadius: '8px',
    background: t.panel,
    boxShadow: t.isDark ? '0 12px 30px rgba(0,0,0,.42)' : '0 12px 30px rgba(28,45,70,.16)',
  });
  if (group) Object.assign(group.style, {
    background: t.panel,
    border: `1px solid ${t.panelBorder}`,
    boxShadow: 'none',
    '--primary': t.highlight.fill,
  });
  if (group) {
    group.style.setProperty('--rpe-chat-text', t.text);
    group.style.setProperty('--rpe-chat-muted', t.muted);
    group.style.setProperty('--rpe-chat-hover', t.cardBg);
  }
}

export default function MapChat({ mapRef, ready, controller, theme }) {
  useAppController(controller);
  const dataServers = useLocalServer(buildDataServer, 'data');
  const appServers = useLocalServer(buildAppControlServer, 'app');
  const controlRef = useRef(null);

  useEffect(() => {
    if (!ready) return undefined;
    const map = mapRef.current;
    if (!map) return undefined;

    let disposed = false;
    let ctrl = null;
    let syncToggle = () => {};

    (async () => {
      // Keep the alpha chat UI out of the critical dashboard bundle. The MCP
      // bridge is available immediately, while the relatively heavy provider/
      // chat UI code is fetched only after a map has actually become usable.
      const { AiChatControl } = await import('@imaps/ai-chat/maplibre');
      if (disposed) return;

      ctrl = new AiChatControl({
        label: LABEL,
        onExpandChange: open => syncToggle(open),
        // CSS lengths, not numbers: a unitless value is dropped and the panel
        // then grows with the conversation past the top of the map instead of
        // scrolling. The height leaves room for the navbar and the button
        // below the panel; --rpe-chat-offset is raised on phones (index.css).
        width: 'min(430px, calc(100vw - 2rem))',
        height: 'min(640px, calc(100vh - var(--rpe-chat-offset, 7.5rem)))',
        screenshot: true,
        chat: {
          title: 'Power Explorer Assistant',
          greeting: 'Ask about capacity, generation, trade, access, tariffs, or tell me how to change the map.',
          placeholder: 'Ask about the power system…',
          systemPrompt: SYSTEM_PROMPT,
          defaultProvider: AI_PROVIDER,
          disabledPlaceholder: 'Loading dashboard data…',
          deployment: chatDeployment(),
        },
      });
      ctrl.localServers = [...dataServers, ...appServers];
      map.addControl(ctrl, 'bottom-right');
      controlRef.current = ctrl;
      syncToggle = addOpenClose(ctrl);
      syncToggle(ctrl.expanded);
      applyTheme(ctrl.element, theme);
    })().catch(error => {
      if (!disposed) console.error('Failed to load Power Explorer Assistant', error);
    });

    return () => {
      disposed = true;
      if (!ctrl) return;
      try { if (map.hasControl(ctrl)) map.removeControl(ctrl); } catch { /* map teardown */ }
      if (controlRef.current === ctrl) controlRef.current = null;
    };
  }, [mapRef, ready]);

  useEffect(() => {
    const ctrl = controlRef.current;
    if (ctrl) ctrl.localServers = [...dataServers, ...appServers];
  }, [dataServers, appServers]);

  useEffect(() => {
    const el = controlRef.current?.element;
    if (el) applyTheme(el, theme);
  }, [theme]);

  return null;
}
