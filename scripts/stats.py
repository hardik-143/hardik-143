import sys
stats = [("5+", "years shipping production apps"),
         ("12+", "live sites on one codebase"),
         ("3", "Sanity plugins on npm")]
themes = {
  "light": dict(fill="#ffffff", stroke="#d1d9e0", num="#1f2328", label="#59636e"),
  "dark":  dict(fill="#151b23", stroke="#3d444d", num="#f0f6fc", label="#9198a1"),
}
W, H, cw, gap = 960, 150, 300, 30
font = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
for name, t in themes.items():
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{font}">']
    for i, (n, l) in enumerate(stats):
        x = i * (cw + gap); cx = x + cw / 2
        parts += [
          f'<rect x="{x+1}" y="1" width="{cw-2}" height="{H-2}" rx="14" fill="{t["fill"]}" stroke="{t["stroke"]}"/>',
          f'<rect x="{cx-14}" y="24" width="28" height="4" rx="2" fill="#F03E2F"/>',
          f'<text x="{cx}" y="84" text-anchor="middle" font-size="44" font-weight="700" fill="{t["num"]}" letter-spacing="-1">{n}</text>',
          f'<text x="{cx}" y="118" text-anchor="middle" font-size="16" fill="{t["label"]}">{l}</text>',
        ]
    parts.append('</svg>')
    open(f"{sys.argv[1]}/stats-{name}.svg", "w").write("\n".join(parts))
