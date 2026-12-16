import sys
from xml.sax.saxutils import escape
out = sys.argv[1]
cards = {
  "seofields": ("SANITY PLUGIN", "sanity-plugin-seofields",
                ["The complete SEO toolkit for Sanity", "Studio: meta, Open Graph, JSON-LD,", "an audit dashboard and helpers."],
                "53k+", "downloads on npm"),
  "analytics": ("SANITY PLUGIN", "sanity-plugin-analytics",
                ["GA4, Search Console and Lighthouse", "dashboards, right inside Sanity", "Studio. No tab-switching."],
                "3k+", "downloads on npm"),
  "pixelkraft": ("WEB APP", "Pixelkraft",
                ["Turn any image into pixel art in the", "browser, with control over pixel", "size and colour palette."],
                "Live", "pixelkraft.thehardik.in"),
}
themes = {
  "light": dict(fill="#ffffff", stroke="#d1d9e0", title="#1f2328", text="#59636e", metric="#1f2328", rule="#eaeef2"),
  "dark":  dict(fill="#151b23", stroke="#3d444d", title="#f0f6fc", text="#9198a1", metric="#f0f6fc", rule="#262c36"),
}
W, H = 300, 210
font = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
for key, (eyebrow, title, lines, metric, mlabel) in cards.items():
    for tn, t in themes.items():
        p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{font}">',
             f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{t["fill"]}" stroke="{t["stroke"]}"/>',
             f'<rect x="24" y="24" width="28" height="4" rx="2" fill="#F03E2F"/>',
             f'<text x="24" y="50" font-size="11" font-weight="600" letter-spacing="1.2" fill="#F03E2F">{eyebrow}</text>',
             f'<text x="24" y="78" font-size="19" font-weight="700" fill="{t["title"]}">{escape(title)}</text>']
        for i, l in enumerate(lines):
            p.append(f'<text x="24" y="{106 + i*20}" font-size="13.5" fill="{t["text"]}">{escape(l)}</text>')
        p += [f'<line x1="24" y1="164" x2="{W-24}" y2="164" stroke="{t["rule"]}"/>',
              f'<text x="24" y="190" font-size="15" fill="{t["text"]}"><tspan font-weight="700" fill="{t["metric"]}">{metric}</tspan>  {escape(mlabel)}</text>',
              f'<text x="{W-24}" y="190" text-anchor="end" font-size="16" font-weight="600" fill="{t["text"]}">↗</text>',
              '</svg>']
        open(f"{out}/project-{key}-{tn}.svg", "w").write("\n".join(p))
