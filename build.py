"""Makes the three invitations from index.html. index.html is the blank version and the main address. Edit index.html only, then run ./push.sh"""
import os, re
HOST = "https://buha-parivar.github.io/"
VERSIONS = {  # folder code: (word on the line, WhatsApp title)
    "u7k2": ("સર્વો", "બુહા પરિવાર સર્વો"),
    "h4m9": ("સજોડે", "બુહા પરિવાર સજોડે"),
    "b3x6": ("&nbsp;", "બુહા પરિવાર"),
}
src = open("index.html", encoding="utf-8").read()

def swap(text, old, new, count):
    assert text.count(old) == count, f"expected {count} x {old!r}, found {text.count(old)}"
    return text.replace(old, new)

for folder, (word, title) in VERSIONS.items():
    s = swap(src, "<b>&nbsp;</b>", f"<b>{word}</b>", 1)
    s = swap(s, 'title" content="બુહા પરિવાર"', f'title" content="{title}"', 2)
    s = swap(s, f'<meta property="og:url" content="{HOST}">', f'<meta property="og:url" content="{HOST}{folder}/">', 1)
    s = re.sub(r'(["\'])(img|music)/', r'\1../\2/', s)
    os.makedirs(folder, exist_ok=True)
    open(f"{folder}/index.html", "w", encoding="utf-8").write(s)
    print("built", folder)
