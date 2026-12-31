# Ícone 7: "Duas línguas em um Ô". Rodar dentro da pasta do app.
from playwright.sync_api import sync_playwright as P
def svg(s,m):
    k=.95 if m else 1
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{s}" height="{s}" viewBox="0 0 512 512" style="display:block"><defs><clipPath id="c"><rect width="512" height="512" rx="{0 if m else 112}"/></clipPath></defs><g clip-path="url(#c)"><rect width="257" height="512" fill="#3527dc"/><rect x="256" width="256" height="512" fill="#ff6d3f"/><g transform="translate(256 256) scale({k}) translate(-256 -250)" fill="none" stroke="#fff6ea"><path d="M194 170 L256 112 L318 170" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/><circle cx="256" cy="302" r="80" stroke-width="52"/></g></g></svg>'''
with P() as p:
    b=p.chromium.launch()
    for n,s,m in(('icon-192',192,0),('icon-512',512,0),('maskable-512',512,1),('apple-180',180,1)):
        g=b.new_page(viewport={'width':s,'height':s});g.set_content(f'<body style="margin:0">{svg(s,m)}');g.screenshot(path=f'icons/{n}.png',omit_background=True)
    b.close()
