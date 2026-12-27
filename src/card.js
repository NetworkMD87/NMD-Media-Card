import { normalizeConfig, buildDevice, chooseFeatured, formatTime, siloPlaybackIdentity,
  playerFields, progressFor } from './media-model.js';
import { styles } from './styles.js';

// Register at document scope: @font-face inside a shadow root is not portable.
// A failed local font request leaves the dashboard font available immediately.
const titleFont = new FontFace('NMD Satoshi',
  `url("${new URL('../assets/fonts/Satoshi-Bold.woff2', import.meta.url).href}")`,
  { style: 'normal', weight: '700', display: 'swap' });
document.fonts.add(titleFont);
titleFont.load().catch(() => {});

// Brand assets are optional, local files. A missing image always leaves its name.
const LOGOS = {
  plex: new URL('../assets/plex.png', import.meta.url).href,
  emby: new URL('../assets/emby.png', import.meta.url).href,
  tivimate: new URL('../assets/tivimate.png', import.meta.url).href,
  silo: new URL('../assets/silo.png', import.meta.url).href,
};
const ICONS = {
  tv: '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
  pause: '<path d="M8 5v14M16 5v14"/>',
  play: '<path d="m8 5 11 7-11 7Z"/>',
  chevron: '<path d="m9 5 7 7-7 7"/>',
};
function node(tag, className, text) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (text !== undefined) element.textContent = text;
  return element;
}
function icon(name, className = '') {
  const span = node('span', className);
  span.setAttribute('aria-hidden', 'true');
  // This template contains only fixed, locally authored icon paths.
  span.innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${ICONS[name]}</svg>`;
  return span;
}

export class NmdMediaCard extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: 'open' });
    const style = node('style');
    style.textContent = styles;
    this._card = node('ha-card');
    this._card.setAttribute('aria-label', 'Media');
    this._announcement = node('span', 'sr-only');
    this._announcement.setAttribute('aria-live', 'polite');
    this.shadowRoot.append(style, this._card, this._announcement);
    this._previous = new Map();
    this._lastEntities = new Map();
    this._refreshProgress = () => this._updateProgress();
    this._waiting = new Set();
    this._siloLookups = new Map();
    this._pending = new Set();
    this._selected = null;
    this._renderKey = '';
    this._error = '';
  }

  setConfig(config) {
    this._clearSiloLookups();
    this._config = normalizeConfig(config);
    this._previous.clear();
    this._lastEntities.clear();
    this._waiting.clear();
    this._selected = null;
    this._error = '';
    this._renderKey = '';
    this._updateSiloMetadata();
    this._update();
  }

  set hass(hass) {
    this._hass = hass;
    const offline = hass?.connected === false;
    const silo = Array.isArray(hass?.config?.components) && hass.config.components.includes('nmd_silo');
    let changed = offline !== this._disconnected || silo !== this._siloEnabled;
    this._disconnected = offline;
    this._siloEnabled = silo;
    // HA may reconnect before replacing its cached player objects.
    for (const {entity} of this._config?.devices ?? []) {
      const last = this._lastEntities.get(entity);
      const current = hass?.states?.[entity];
      if (offline) this._waiting.add(entity);
      else if (current !== last?.source) this._waiting.delete(entity);
      if (!this._offline(entity) && !this._matches(last, current, entity)) changed = true;
    }
    if (!changed) return;
    if (offline) this._clearSiloLookups();
    else this._updateSiloMetadata();
    this._update();
  }
  get hass() { return this._hass; }

  _matches(last, current, entity) {
    return last && last.source === current && last.state === current?.state
      && last.platform === this._hass?.entities?.[entity]?.platform
      && playerFields.every(field => Object.is(last.fields[field],current?.attributes?.[field]));
  }

  _offline(entity) {
    return this._hass?.connected === false || this._waiting.has(entity);
  }

  connectedCallback() {
    document.addEventListener('visibilitychange',this._refreshProgress);
    this._inView = true;
    if (typeof IntersectionObserver !== 'undefined') {
      this._observer = new IntersectionObserver((entries, observer) => {
        if (observer !== this._observer) return;
        this._inView = entries[entries.length - 1].isIntersecting;
        this._updateProgress();
      });
      this._observer.observe(this);
    }
    this._updateSiloMetadata();
    this._update();
  }
  disconnectedCallback() {
    document.removeEventListener('visibilitychange',this._refreshProgress);
    this._observer?.disconnect();
    this._observer = null;
    clearInterval(this._timer);
    this._timer = null;
    this._clearSiloLookups();
  }
  getCardSize() { return Math.max(2, Math.ceil(this._card.getBoundingClientRect().height / 50)); }
  getGridOptions() { return { columns: 12, min_columns: 6 }; }

  _devices() {
    const states = this._hass?.states ?? {};
    return this._config.devices.map(device => {
      const previous = this._previous.get(device.entity);
      if (this._offline(device.entity)) {
        const cached = previous ?? buildDevice(device, states[device.entity]);
        return {...cached, statusLabel:'Disconnected', offline:true};
      }
      const source = states[device.entity];
      const last = this._lastEntities.get(device.entity);
      const siloMetadata = this._siloLookups.get(device.entity)?.metadata ?? null;
      if (previous && last?.siloMetadata === siloMetadata && this._matches(last,source,device.entity)) return previous;
      const platform = this._hass?.entities?.[device.entity]?.platform;
      const fields = {};
      for (const field of playerFields) fields[field] = source?.attributes?.[field];
      this._lastEntities.set(device.entity, {source, state:source?.state, platform, siloMetadata, fields});
      const value = buildDevice(device, source, {previous, platform, siloMetadata});
      this._previous.set(device.entity, value);
      return value;
    });
  }

  _clearSiloLookups() {
    for (const lookup of this._siloLookups.values()) clearTimeout(lookup.timer);
    this._siloLookups.clear();
  }

  _updateSiloMetadata() {
    if (!this.isConnected || !this._config || this._hass?.connected === false) return;
    const players = new Map();
    if (this._siloEnabled) {
      for (const device of this._config.devices) {
        const entity = this._hass?.states?.[device.entity];
        const platform = this._hass?.entities?.[device.entity]?.platform;
        const identity = siloPlaybackIdentity(device, entity, platform);
        if (identity !== null) players.set(device.entity, identity);
      }
    }

    for (const [entity, lookup] of this._siloLookups) {
      if (players.get(entity) !== lookup.identity) {
        clearTimeout(lookup.timer);
        this._siloLookups.delete(entity);
      }
    }

    for (const [entity, identity] of players) {
      if (this._siloLookups.has(entity)) continue;
      const lookup = { identity, metadata: null, attempts: 0, timer: null };
      this._siloLookups.set(entity, lookup);
      this._requestSiloMetadata(entity, lookup);
    }
  }

  _isCurrentSiloLookup(entity, lookup) {
    if (this._siloLookups.get(entity) !== lookup || !this._hass || this._hass.connected === false) return false;
    const device = this._config?.devices.find(item => item.entity === entity);
    if (!device) return false;
    return siloPlaybackIdentity(device, this._hass.states?.[entity], this._hass.entities?.[entity]?.platform)
      === lookup.identity;
  }

  async _requestSiloMetadata(entity, lookup) {
    if (!this._isCurrentSiloLookup(entity, lookup) || typeof this._hass?.callWS !== 'function') return;
    let response;
    try {
      response = await this._hass.callWS({ type: 'nmd_silo/episode', entity_id: entity });
    } catch {
      // Authentication, permissions, and removed integrations all fall back
      // to the player's own metadata. Retry only explicit transient responses.
      if (this._isCurrentSiloLookup(entity, lookup)) {
        lookup.metadata = null;
        this._update();
      }
      return;
    }
    if (!this._isCurrentSiloLookup(entity, lookup)) return;

    if (response?.state === 'retry') {
      lookup.metadata = null;
      lookup.attempts += 1;
      const retryDelay = Math.min(30_000 * (2 ** Math.min(lookup.attempts - 1, 4)), 300_000);
      lookup.timer = setTimeout(() => {
        lookup.timer = null;
        this._requestSiloMetadata(entity, lookup);
      }, retryDelay);
      this._update();
      return;
    }

    lookup.metadata = response?.state === 'ready' && response.attributes
      ? { state: 'ready', attributes: response.attributes }
      : null;
    this._update();
  }

  _update() {
    if (!this._config) return;
    this._views = this._devices();
    const featured = chooseFeatured(this._views, this._selected);
    this._selected = featured?.entity ?? null;
    // Position changes do not replace buttons or images and disturb keyboard focus.
    const renderKey = JSON.stringify({
      views: this._views.map(({progress, ...view}) => ({...view, hasProgress:!!progress})),
      selected: this._selected, pending:[...this._pending], error:this._error,
    });
    if (renderKey !== this._renderKey) {
      this._renderKey = renderKey;
      this._render(featured);
    }
    this._updateProgress();
  }

  _render(featured) {
    const focusKey = this.shadowRoot.activeElement?.dataset.focus;
    this._card.replaceChildren();
    this._card.classList.toggle('disconnected', featured ? !!featured.offline : this._views.every(view => view.offline));
    this._progress = null;
    if (!featured) {
      this._renderIdle();
    } else {
      this._renderFeature(featured);
      const others = this._views.filter(view => view.entity !== featured.entity);
      if (others.length) {
        const footer = node('div', 'others');
        for (const view of others.filter(view => view.active)) footer.append(this._preview(view));
        const inactive = others.filter(view => !view.active);
        if (inactive.length) {
          const rest = node('div', 'rest');
          for (const view of inactive) rest.append(node('span', '', `${view.name} · ${view.statusLabel}`));
          footer.append(rest);
        }
        this._card.append(footer);
      }
    }
    if (this._error) {
      const error = node('p','error',this._error);
      error.setAttribute('role','alert');
      this._card.append(error);
    }
    if (focusKey) {
      const controls = [...this.shadowRoot.querySelectorAll('[data-focus]')];
      // After a room switch the previous preview disappears; keep focus on a preview.
      const next = controls.find(control => control.dataset.focus === focusKey)
        ?? (focusKey.startsWith('room:') ? controls.find(control => control.dataset.focus.startsWith('room:')) : null)
        ?? controls[0];
      next?.focus({preventScroll:true});
    }
  }

  _renderIdle() {
    const idle = node('div','idle');
    const top = node('div','idle-top');
    const titleGroup = node('div');
    const uncertain = this._views.some(view => ['unknown','unavailable'].includes(view.status));
    const allUnavailable = this._views.every(view => view.status === 'unavailable');
    const disconnected = this._views.every(view => view.offline);
    titleGroup.append(node('div','brand','MEDIA'),node('h2','',disconnected ? 'Disconnected' : allUnavailable ? 'Devices unavailable' : uncertain ? 'No confirmed playback' : 'Nothing playing'));
    top.append(icon('tv','tv'), titleGroup);
    const statuses = node('div','statuses');
    for (const view of this._views) {
      const status = node('span');
      status.append(node('span','status-name',view.name),node('span','',view.statusLabel));
      statuses.append(status);
    }
    idle.append(top,statuses);
    this._card.append(idle);
  }

  _image(url, className) {
    const image = node('img',className);
    image.alt = '';
    image.hidden = true;
    image.referrerPolicy = 'no-referrer';
    image.addEventListener('load', () => { image.hidden = false; });
    image.addEventListener('error', () => { image.hidden = true; });
    image.src = this._resolveImage(url);
    return image;
  }

  _resolveImage(url) {
    return url.startsWith('/') && this._hass?.hassUrl ? this._hass.hassUrl(url) : url;
  }

  _app(view) {
    const app = node('span',view.appKey === 'tivimate' ? 'app app-tivimate' : 'app');
    if (!view.appName) return app;
    app.setAttribute('role','img');
    app.setAttribute('aria-label',view.appName);
    const text = node('span','',view.appName);
    text.setAttribute('aria-hidden','true');
    const url = Object.hasOwn(this._config.app_logos,view.appKey) ? this._config.app_logos[view.appKey]
      : Object.hasOwn(LOGOS,view.appKey) ? LOGOS[view.appKey] : null;
    if (url) {
      const image = this._image(url,'');
      image.width = 24;
      image.height = 24;
      image.addEventListener('load', () => { text.hidden = true; });
      image.addEventListener('error', () => { text.hidden = false; });
      app.append(image);
    }
    app.append(text);
    return app;
  }

  _renderFeature(view) {
    const feature = node('section','feature');
    feature.setAttribute('aria-label',`${view.name}: ${view.statusLabel}`);
    if (view.artwork) feature.append(this._image(view.artwork,'backdrop'));
    const top = node('div','topline');
    top.append(node('span','room',view.name),node('span','state',`· ${view.statusLabel}`),this._app(view));
    const content = node('div','content');
    const text = node('div','title-group');
    if (!view.titleIsAppFallback) text.append(node('h2','title',view.title));
    if (view.detail) text.append(node('div','detail',view.detail));
    content.append(text);
    if (view.action) {
      const button = node('button','control');
      button.type = 'button';
      button.dataset.focus = `control:${view.entity}`;
      const pause = view.action === 'media_pause';
      button.setAttribute('aria-label',`${pause ? 'Pause' : 'Resume'} ${view.name}`);
      const pending = this._pending.has(view.entity);
      // Remain focusable while awaiting HA; the click handler rejects duplicates.
      button.disabled = !!view.offline;
      button.setAttribute('aria-disabled',String(pending || button.disabled));
      button.setAttribute('aria-busy',String(pending));
      button.append(icon(pause ? 'pause' : 'play'));
      button.addEventListener('click', () => this._control(view.entity));
      content.append(button);
    }
    feature.append(top,content);
    if (view.progress) {
      const timing = node('div','timing');
      const elapsed = node('span');
      const duration = node('span');
      const track = node('div','track');
      track.setAttribute('role','progressbar');
      track.setAttribute('aria-label',`${view.name} playback progress`);
      track.setAttribute('aria-valuemin','0');
      track.setAttribute('aria-valuemax','100');
      const fill = node('div','fill');
      track.append(fill);
      timing.append(elapsed,track,duration);
      feature.append(timing);
      this._progress = {entity:view.entity,elapsed,duration,track,fill};
    } else {
      const limited = ['app','on'].includes(view.status) ? 'Playback not confirmed' : 'Progress unavailable';
      feature.append(node('div','limited',limited));
    }
    this._card.append(feature);
  }

  _preview(view) {
    const button = node('button','other');
    button.type = 'button';
    button.dataset.focus = `room:${view.entity}`;
    button.setAttribute('aria-label',`Show ${view.name}: ${view.title}`);
    if (view.artwork) button.append(this._image(view.artwork,'thumb'));
    const text = node('span','other-text');
    text.append(node('div','other-meta',`${view.name} · ${view.statusLabel}${view.appName ? ` · ${view.appName}` : ''}`),node('div','other-title',view.titleIsAppFallback ? view.detail : view.title));
    button.append(text,icon('chevron','chevron'));
    button.addEventListener('click', () => {
      this._selected = view.entity;
      this._error = '';
      this._update();
      this._announcement.textContent = `Featured room: ${view.name}.`;
    });
    return button;
  }

  _updateProgress() {
    const view = this._progress && this._previous.get(this._progress.entity);
    // Only advance timing accepted with this item, even if the host mutates its state in place.
    const attributes = this._lastEntities.get(this._progress?.entity)?.fields;
    const playing = view?.progress && view.status === 'playing' && !this._offline(view.entity);
    if (playing) view.progress = progressFor(attributes,view.status);
    const ticking = playing && view.progress && view.progress.position < view.progress.duration
      && typeof attributes.media_position_updated_at === 'string'
      && Number.isFinite(Date.parse(attributes.media_position_updated_at))
      && this.isConnected && !document.hidden && this._inView;
    if (ticking && !this._timer) this._timer = setInterval(this._refreshProgress,1000);
    if (!ticking && this._timer) {
      clearInterval(this._timer);
      this._timer = null;
    }
    if (!view?.progress) return;
    const {elapsed,duration,track,fill} = this._progress;
    elapsed.textContent = formatTime(view.progress.position);
    duration.textContent = formatTime(view.progress.duration);
    fill.style.width = `${view.progress.percent}%`;
    track.setAttribute('aria-valuenow',String(Math.round(view.progress.percent)));
    track.setAttribute('aria-valuetext',`${elapsed.textContent} of ${duration.textContent}`);
  }

  async _control(entity) {
    if (this._offline(entity) || this._pending.has(entity)) return;
    // Re-read capabilities and state when clicked, never use a stale rendered action.
    const device = this._config.devices.find(item => item.entity === entity);
    if (!device) return;
    const view = buildDevice(device,this._hass?.states?.[entity], {
      previous:this._previous.get(entity), platform:this._hass?.entities?.[entity]?.platform,
    });
    if (!view.action || !this._hass?.callService) return;
    this._pending.add(entity);
    const requestConfig = this._config;
    this._error = '';
    this._update();
    try {
      await this._hass.callService('media_player',view.action,{entity_id:entity});
    } catch {
      // Do not expose backend errors or token-bearing URLs in the dashboard.
      if (this._config === requestConfig) this._error = `Could not ${view.action === 'media_pause' ? 'pause' : 'resume'} ${view.name}. Try again.`;
    } finally {
      this._pending.delete(entity);
      this._update();
    }
  }
}

if (!customElements.get('nmd-media-card')) customElements.define('nmd-media-card',NmdMediaCard);
window.customCards = window.customCards || [];
if (!window.customCards.some(card => card.type === 'nmd-media-card')) {
  window.customCards.push({type:'nmd-media-card',name:'NMD Media Card',description:'Compact playback across your rooms.',preview:false});
}
