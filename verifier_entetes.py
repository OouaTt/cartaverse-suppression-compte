"""Les empreintes de _headers sont-elles celles des blocs <style> des pages ?"""
import base64
import hashlib
import pathlib
import re
import sys

ici = pathlib.Path(__file__).parent
entetes = (ici / "_headers").read_text(encoding="utf-8")
ko = 0
for page in sorted(ici.glob("*.html")):
    texte = page.read_text(encoding="utf-8")
    if re.search(r"<script|\sstyle=|\son\w+=", texte):
        print("script, style ou gestionnaire intégré :", page.name)
        ko += 1
    for bloc in re.findall(r"<style>(.*?)</style>", texte, re.S):
        h = base64.b64encode(hashlib.sha256(bloc.encode()).digest()).decode()
        if f"'sha256-{h}'" not in entetes:
            print("empreinte absente :", page.name, h)
            ko += 1
print("OK" if not ko else f"{ko} problème(s)")
sys.exit(bool(ko))
