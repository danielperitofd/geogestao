from pathlib import Path
import json
p=Path(__file__).resolve().parent
css=(p/'style.css').read_text(); js=(p/'app.js').read_text(); refs=(p/'refs.json').read_text().replace('<','\\u003c')
head='''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#132b2a"><title>GeoGestão</title><style>'''+css+'''</style></head><body>
<div class="app" id="app"><div class="overlay" data-action="menu"></div><aside><div class="brand"><svg viewBox="0 0 36 36" fill="none" stroke="#6ee7b7" stroke-width="1.8"><path d="M18 3 30 10 30 25 18 32 6 25 6 10Z"/><circle cx="18" cy="17.5" r="4"/></svg>GeoGestão</div><div class="navlabel">GESTÃO OPERACIONAL</div><nav id="nav" aria-label="Menu principal"></nav><div class="profile"><div class="avatar">A</div><div><strong id="profile-name">Ademário</strong><small id="profile-role">Administrador · demonstração</small></div></div></aside><main class="main"><div class="topbar"><button type="button" class="btn menu-toggle" data-action="menu" aria-label="Abrir menu">☰</button><div class="crumb" id="crumb">GeoGestão</div><div class="top-actions"><button class="btn secondary-top" data-action="go:11">Relatórios</button><button class="btn primary" data-action="new-budget">+ Novo orçamento</button></div></div><div class="content" id="content">Carregando…</div></main></div>
<dialog id="modal"><div class="modal-head"><h2 id="modal-title"></h2><button type="button" class="close" data-action="close" aria-label="Fechar">×</button></div><div class="modal-body" id="modal-body"></div></dialog><div id="toast" role="status" hidden></div><input type="file" id="import-file" accept="application/json,.json" hidden><script>window.GEO_REFS='''+refs+''';</script>'''
end='<script>'+js+'</script></body></html>'
(p/'index.html').write_text(head+end,encoding='utf8')
# Server version uses Django template with JSON-safe context and CSRF token.
server=head.replace('Ademário</strong>','{{ request.user.username }}</strong>').replace('Administrador · demonstração</small>','Área autenticada</small><form method="post" action="{% url \'logout\' %}">{% csrf_token %}<button type="submit" style="background:none;border:0;padding:0;color:#c1d1cf;font-size:11px;cursor:pointer">Sair</button></form>')
server+='<script>window.GEO_SERVER=true;window.GEO_CSRF="{{ csrf_token }}";</script>'+end
# Avoid Django interpreting incidental template-like syntax inside JS/CSS; none expected.
(p/'templates').mkdir(exist_ok=True);(p/'templates'/'app.html').write_text(server,encoding='utf8')
