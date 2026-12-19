import {argbFromHex, hexFromArgb, Hct, SchemeTonalSpot, MaterialDynamicColors, Blend} from '@material/material-color-utilities';
const seed = argbFromHex('#3b6a7a');
const roles = ['primary','onPrimary','primaryContainer','onPrimaryContainer','secondary','onSecondary','secondaryContainer','onSecondaryContainer','tertiary','onTertiary','tertiaryContainer','onTertiaryContainer','error','onError','errorContainer','onErrorContainer','surface','onSurface','onSurfaceVariant','surfaceContainerLowest','surfaceContainerLow','surfaceContainer','surfaceContainerHigh','surfaceContainerHighest','outline','outlineVariant','inverseSurface','inverseOnSurface','inversePrimary','scrim','shadow','surfaceTint'];
const kebab = s => s.replace(/[A-Z]/g, m => '-' + m.toLowerCase());
function scheme(dark){
  const s = new SchemeTonalSpot(Hct.fromInt(seed), dark, 0.25); // 0.5 = medium contrast
  const out = {};
  for (const r of roles){ const dc = MaterialDynamicColors[r]; if (dc) out[kebab(r)] = hexFromArgb(dc.getArgb(s)); }
  // harmonized custom colours for "keep" (green) and "warn" (amber)
  const g = Blend.harmonize(argbFromHex('#2e7d32'), seed), a = Blend.harmonize(argbFromHex('#b26a00'), seed);
  const tone = (argb, t) => hexFromArgb(Hct.from(Hct.fromInt(argb).hue, Math.min(Hct.fromInt(argb).chroma, 48), t).toInt());
  out['x-keep'] = tone(g, dark ? 80 : 35); out['x-keep-container'] = tone(g, dark ? 25 : 92);
  out['x-warn'] = tone(a, dark ? 80 : 40); out['x-warn-container'] = tone(a, dark ? 25 : 92);
  return out;
}
const L = scheme(false), D = scheme(true);
const lum = h => { const c=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255).map(v=>v<=.03928?v/12.92:((v+.055)/1.055)**2.4); return .2126*c[0]+.7152*c[1]+.0722*c[2]; };
const cr = (a,b) => { const x=lum(a), y=lum(b); return ((Math.max(x,y)+.05)/(Math.min(x,y)+.05)).toFixed(1); };
console.log(JSON.stringify({L, D}));
console.error('contrast light text/surface', cr(L['on-surface'], L['surface']), 'variant', cr(L['on-surface-variant'], L['surface']), 'primary', cr(L['primary'], L['surface']));
console.error('contrast dark  text/surface', cr(D['on-surface'], D['surface']), 'variant', cr(D['on-surface-variant'], D['surface']), 'primary', cr(D['primary'], D['surface']));
