# CSI Assistance : créer votre logiciel d'assistance à distance

CSI Assistance est votre propre « AnyDesk ». C'est le logiciel libre RustDesk, compilé avec votre nom, votre logo, l'adresse de votre serveur et votre clé de sécurité. Le même programme sert au client (il affiche son identifiant) et au technicien (il saisit l'identifiant pour se connecter).

## Ce qui est déjà prêt dans ce dossier

| Élément | Fichier |
|---|---|
| Logo | `marque/logo.svg`, `marque/logo-1024.png` |
| Icônes Windows, macOS, Android | `csi/icones/` |
| Configuration (nom, serveur, clé) | `csi/config.env` : **seule la ligne SERVEUR reste à remplir** |
| Script de marque appliqué à chaque compilation | `csi/marque.sh` |
| Script qui branche la marque dans la compilation GitHub | `csi/preparer-depot.py` |
| Clé du serveur (déjà intégrée) | `../serveur/cles/` |

Ces scripts ont été testés sur le code RustDesk du 2 décembre 2026 : le serveur, la clé, le nom et les icônes sont bien remplacés.

## Étape 1 : obtenir une adresse et un serveur

L'adresse est inscrite dans le logiciel. Choisissez-la une fois pour toutes ; un nom de domaine permet de changer de VPS plus tard sans recompiler.

**Nom de domaine** (une des deux options) :
- **Recommandé** : un domaine à vous en `.com` ou `.net` chez Namecheap, Porkbun ou OVH, environ 10 à 15 € par an. Vous créerez le sous-domaine `assistance.votredomaine.com`.
- **Gratuit pour démarrer** : un sous-domaine DuckDNS (duckdns.org), par exemple `csi-assistance.duckdns.org`. Il suffit d'un compte Google ou GitHub pour se connecter.

**VPS Linux Ubuntu**, 1 vCPU et 1 Go de RAM suffisent : Hetzner, Contabo ou OVH, à partir d'environ 5 € par mois. Le paiement se fait par carte Visa ou Mastercard, y compris les cartes virtuelles proposées par les banques et les opérateurs Mobile Money au Burkina.

Ensuite :
1. Faites pointer le nom de domaine vers l'adresse IP du VPS (enregistrement DNS de type A).
2. Installez le serveur avec `../serveur/installer.sh`, en copiant à côté le dossier `cles/` (voir `../serveur/GUIDE.md`).

## Étape 2 : compiler CSI Assistance avec GitHub (gratuit)

1. Créez une copie (fork) de https://github.com/rustdesk/rustdesk sur votre compte GitHub.
2. Copiez le dossier `csi/` à la racine de cette copie.
3. Dans `csi/config.env`, remplacez `A_REMPLACER` par votre adresse, par exemple `SERVEUR="assistance.votredomaine.com"`.
4. À la racine, lancez `python3 csi/preparer-depot.py`, puis commitez et poussez.
5. Sur GitHub, ouvrez Settings, puis Actions, puis General :
   - cochez « Allow all actions » ;
   - choisissez « Read and write permissions ».
6. Dans l'onglet Actions, ouvrez « Flutter Nightly Build », puis cliquez sur « Enable workflow » et sur « Run workflow ».
7. Après une à deux heures, les fichiers sont dans Releases, puis « nightly » : `.exe` pour Windows, `.dmg` pour macOS, `.apk` pour Android.

Claude peut faire les étapes 1 à 6 pour vous dès que l'adresse est choisie.

## Étape 3 : distribuer

- Hébergez les fichiers, ou utilisez directement les liens de la page Releases.
- Mettez ces liens dans le bouton « Assistance à distance » de vos logiciels (`agentWindows`, `agentMac`, `agentAndroid`).

## À savoir

- **Avertissement Windows et macOS.** Sans certificat de signature de code, Windows SmartScreen et macOS affichent un avertissement au premier lancement : le client clique sur « Informations complémentaires », puis « Exécuter quand même ». Un certificat de signature coûte environ 100 à 300 € par an.
- **Licence AGPL.** RustDesk est sous licence AGPL. Vous pouvez l'utiliser et le distribuer à vos clients, à condition que le code modifié reste disponible, ce que fait le fork public.
- **Nom interne.** Le nom interne est `CSI-Assistance`, sans espace, car il sert aussi de nom de dossier et de service. Sur Android, le nom affiché est « CSI Assistance ».
- **Fichiers encore nommés « rustdesk ».** Le fichier `.app` macOS et certains noms de fichiers gardent « rustdesk ». Les renommer demande des changements plus profonds de la compilation, à faire plus tard si besoin.
