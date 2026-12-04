"""A lancer UNE fois à la racine de votre copie (fork) de RustDesk, puis commiter.
Ajoute l'étape « Marque CSI » après chaque récupération du code (avec sous-modules) dans le workflow de compilation."""
import re
p = '.github/workflows/flutter-build.yml'
lignes = open(p, encoding='utf-8').read().split('\n')
if any('csi/marque.sh' in l for l in lignes):
    raise SystemExit('Déjà préparé.')
sortie, i, n = [], 0, 0
while i < len(lignes):
    l = lignes[i]
    m = re.match(r'^( *)(- )?(name|uses|if): ', l)
    if m and m.group(2):
        ind = len(m.group(1))
        # bloc de l'étape : lignes suivantes plus indentées que le tiret
        j = i + 1
        while j < len(lignes) and (lignes[j].strip() == '' or len(lignes[j]) - len(lignes[j].lstrip()) > ind):
            j += 1
        while j > i + 1 and lignes[j - 1].strip() == '':
            j -= 1
        bloc = lignes[i:j]
        sortie += bloc
        texte = '\n'.join(bloc)
        if 'actions/checkout@' in texte and re.search(r'submodules: *recursive', texte):
            e = ' ' * ind
            sortie += ['', e + '- name: Marque CSI', e + '  shell: bash', e + '  run: bash csi/marque.sh']
            n += 1
        i = j
        continue
    sortie.append(l)
    i += 1
open(p, 'w', encoding='utf-8').write('\n'.join(sortie))
print(n, 'étapes ajoutées')
