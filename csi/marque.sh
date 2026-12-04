#!/usr/bin/env bash
# Applique la marque CSI (nom, icônes, serveur, clé) au code RustDesk avant la compilation.
# Lancé automatiquement par GitHub Actions depuis la racine du dépôt.
set -euo pipefail
ICI="$(cd "$(dirname "$0")" && pwd)"
source "$ICI/config.env"
if [ -z "${SERVEUR:-}" ] || [ "$SERVEUR" = "A_REMPLACER" ]; then
  echo "ERREUR : renseignez SERVEUR dans csi/config.env avant de compiler." >&2; exit 1
fi
cp -R "$ICI/icones/." .
python3 - "$SERVEUR" "$CLE" "$NOM" <<'PY'
import re, sys
serveur, cle, nom = sys.argv[1:4]
p = 'libs/hbb_common/src/config.rs'
s = open(p, encoding='utf-8').read()
regles = [
  (r'pub const RENDEZVOUS_SERVERS: &\[&str\] = &\[[^\]]*\];', 'pub const RENDEZVOUS_SERVERS: &[&str] = &["%s"];' % serveur),
  (r'pub const RS_PUB_KEY: &str = "[^"]*";', 'pub const RS_PUB_KEY: &str = "%s";' % cle),
  (r'APP_NAME: RwLock<String> = RwLock::new\("RustDesk"\.to_owned\(\)\);', 'APP_NAME: RwLock<String> = RwLock::new("%s".to_owned());' % nom),
]
for motif, rempl in regles:
    s, n = re.subn(motif, lambda m: rempl, s)
    if n != 1: sys.exit('Motif introuvable dans %s : %s' % (p, motif))
open(p, 'w', encoding='utf-8').write(s)
m = 'flutter/android/app/src/main/AndroidManifest.xml'
t = open(m, encoding='utf-8').read()
t, n = re.subn(r'android:label="RustDesk"', 'android:label="CSI Assistance"', t, count=1)
if n != 1: sys.exit('Libellé Android introuvable')
open(m, 'w', encoding='utf-8').write(t)
print('Marque appliquée :', nom, '->', serveur)
PY
