import random, re

p = "github-metrics.svg"
s = open(p, encoding="utf-8").read()
w, h = 480, int(re.search(r'height="(\d+)"', s).group(1))
if 'id="xmas"' not in s:
    if 'viewBox=' not in s[:s.index('>')]:
        s = s.replace(f'width="{w}" height="{h}"', f'viewBox="0 0 {w} {h}" width="{w}" height="{h}"', 1)
    colors = {"#ebedf0": "#eef8ff", "#9be9a8": "#8fd6a5", "#40c463": "#2e9e5b",
              "#30a14e": "#c62f3b", "#216e39": "#9e1b2a"}
    for old, new in colors.items():
        s = s.replace(old, new)

    css = ("<style>h2,h3{color:#ffd66b!important}h2 svg,h3 svg{fill:#ffd66b!important}"
           "svg{color:#e8f4fc}.field{color:#e8f4fc}"
           "@keyframes fall{from{transform:translateY(-10px)}to{transform:translateY(%dpx)}}</style>" % (h + 10))
    bg = f'<rect id="xmas" width="{w}" height="{h}" rx="12" fill="#0b1e3f"/>'
    random.seed(25)
    snow = ""
    for _ in range(70):
        d = random.uniform(5, 12)
        snow += (f'<circle cx="{random.randint(0, w)}" cy="0" r="{random.uniform(1, 2.8):.1f}" fill="#fff" '
                 f'opacity="{random.uniform(.4, .9):.2f}" style="animation:fall {d:.1f}s linear -{random.uniform(0, d):.1f}s infinite"/>')

    start = s.index(">") + 1
    end = s.rindex("</svg>")
    s = s[:start] + bg + s[start:end] + css + snow + s[end:]
    open(p, "w", encoding="utf-8").write(s)
