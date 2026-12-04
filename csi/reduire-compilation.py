"""Version d'essai : compile seulement Windows x64 et Android, pour tenir dans les minutes gratuites
d'un dépôt GitHub privé. Supprime aussi les workflows qui se lanceraient à chaque push ou chaque nuit."""
import os, re
W = '.github/workflows/'
garder = {'flutter-build.yml', 'flutter-nightly.yml', 'bridge.yml', 'third-party-RustDeskTempTopMostWindow.yml'}
for f in os.listdir(W):
    if f not in garder:
        os.remove(W + f)
n = open(W + 'flutter-nightly.yml', encoding='utf-8').read()
n = re.sub(r'  schedule:\n(    #[^\n]*\n)?    - cron: [^\n]*\n', '', n)
open(W + 'flutter-nightly.yml', 'w', encoding='utf-8').write(n)
p = W + 'flutter-build.yml'
s = open(p, encoding='utf-8').read()
off = ['generate-sbom', 'build-for-windows-sciter', 'build-rustdesk-ios', 'build-for-macOS', 'publish-signed-update-metadata',
       'publish_unsigned', 'build-rustdesk-linux', 'build-rustdesk-linux-riscv64', 'build-rustdesk-linux-sciter', 'build-appimage', 'build-flatpak']
for job in off:
    m = re.search(r'^  %s:\n' % re.escape(job), s, re.M)
    if not m: raise SystemExit('Job introuvable : ' + job)
    fin = re.search(r'^  [A-Za-z0-9_-]+:\n', s[m.end():], re.M)
    bloc = s[m.end(): m.end() + (fin.start() if fin else len(s) - m.end())]
    entete = re.match(r'((?:    [^\n]*\n)*?)(    steps:|    strategy:|      )', bloc)
    bloc2, k = re.subn(r'^    if: [^\n]*\n', '    if: false\n', bloc, count=1, flags=re.M)
    if not k: bloc2 = '    if: false\n' + bloc
    s = s[:m.end()] + bloc2 + s[m.end() + len(bloc):]
# Windows ARM retiré
s, k = re.subn(r'          - \{\n              target: aarch64-pc-windows-msvc,.*?\n            \}\n', '', s, count=1, flags=re.S)
if k != 1: raise SystemExit('Entrée Windows ARM introuvable')
open(p, 'w', encoding='utf-8').write(s)
print('Compilation réduite à Windows x64 et Android.')
