from pathlib import Path
root=Path(__file__).resolve().parents[1]; d=root/'docs'
h=(d/'index.html').read_text();h=h.replace('<link rel="stylesheet" href="style.css">','<style>'+ (d/'style.css').read_text()+'</style>')
for f in ('data.js','engine.js','app.js'):
    h=h.replace(f'<script src="{f}"></script>','<script>'+ (d/f).read_text()+'</script>')
(root/'GridSignal.html').write_text(h)
