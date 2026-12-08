"""Replaces the focused field's content on the iOS simulator. Usage: python3 scripts/ios/type.py "text"

DIAGNOSTIC 08/12/2026 (Repère, Martine et Camille) : l'app quittait à chaque saisie, 5 fois sur 5, sans rapport de
plantage. L'ancienne version commençait par Cmd+A (code HID 4) ; sur une disposition AZERTY, la touche physique 4 est
« q » : Cmd+A devenait Cmd+Q et fermait l'app (le workflow le dit déjà en commentaire). Désormais :
- aucun raccourci Cmd pour vider le champ : 60 retours arrière (code 42, identique sur toutes les dispositions) ;
- texte ASCII : tapé lettre par lettre (axe type), comme une vraie personne ;
- texte accentué : collé (presse-papiers du simulateur + Cmd+V) ; si le collage échoue, tapé sans accents ;
- chaque étape est écrite dans results/<persona>/type-log.txt, pour relire ce qui s'est passé.
"""
import os, subprocess, sys, time, unicodedata

UDID, t = os.environ["UDID"], sys.argv[1]
JOURNAL = os.path.join("results", os.environ.get("PERSONA", "inconnu"), "type-log.txt")


def note(msg):
    os.makedirs(os.path.dirname(JOURNAL), exist_ok=True)
    with open(JOURNAL, "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%H:%M:%S')} {msg}\n")


def axe(*a):
    r = subprocess.run(["axe", *a, "--udid", UDID], capture_output=True, text=True)
    note(f"axe {' '.join(a[:2])} -> {r.returncode} {(r.stderr or r.stdout).strip()[-120:]}")
    return r


note(f"saisie demandée : {t!r}")
axe("key-sequence", "--keycodes", ",".join(["42"] * 60), "--delay", "0.02")   # vider : retours arrière seulement
if t.isascii():
    r = axe("type", t)
else:
    paste = subprocess.run(["xcrun", "simctl", "pbcopy", UDID], input=t, text=True, capture_output=True)
    note(f"pbcopy -> {paste.returncode}")
    r = axe("key-combo", "--modifiers", "227", "--key", "25") if paste.returncode == 0 else paste  # Cmd+V
    if r.returncode:
        r = axe("type", unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode())
print("failed: " + (r.stderr or r.stdout)[-300:] if r.returncode else "typed: check it on the next screenshot")
