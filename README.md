# &nbsp;<sup><img src="assets/7790cdbd-ae6b-4e98-8991-4935446e5a3d.png" width="37" align="middle"></sup>&nbsp; HASHING

- ***Ziel:*** *Eindeutigen digitalen Fingerabdruck von Daten erzeugen*
- ***Zweck:*** *Beweisen, dass Daten dem Original entsprechen*

---

### 🔑 Kryptografie: [Basics](https://gist.github.com/cimdatapaw/d68b3d24998534963796ca7ddf49f55d)

---

## Quick Dive

<h4><details><summary>&nbsp;<b>Hashfunction</b></summary><h4>

```
  - Berechnet aus beliebig (kleinen/großen) Daten einheitliches Output-Format
  - Fixed Length: Egal wie lang Input ist, der Output bleibt gleich lang
  - Avalanche Effect: Bereits kleine Änderungen im Input bewirken völlig andere Outputs
  - Einwegfunktion: Input kann nicht aus Output zurückgerechnet werden (unidirectional)
  - Identifikation: Berechnet für identische Inputs immer denselben Output (deterministisch)
```

</h4></details></h4>
<h4><details><summary>&nbsp;<b>Hash</b></summary><h4>

```
  - Hashfunction Output: Eindeutiger digitaler Fingerabdruck für Daten
  - Damit lässt sich z.B. beweisen, ob Daten sich verändert haben oder nicht
  - Unidirektional (Einweg): Kann nicht entschlüsselt werden
  - Man nennt den Output einer Hashfunction auch "Digest"
```

</h4></details></h4>
<h4><details><summary>&nbsp;<b>SHA256</b></summary><h4>

```
  - SHA = Secure Hash Algorithm
  - Eine spezifische Hashfunction der SHA-2 Familie
  - SHA-256 liefert unabhängig vom Input immer exakt 256 Bit (32 Bytes)
  - Standardmäßig als 64-stellige Hexadezimalzahl dargestellt.
  - Wird (noch) als sicherer Kryptografiealgorithmus gewertet.
  - Wird häufig eingesetzt (z.B. Passwortverschlüsselung, Blockchains, uvm).
```

</h4></details></h4>
<h4><details><summary>&nbsp;<b>Ursprung</b></summary><h4>

```
  - Der gängigsten modernen Hashfunktionen liegt in den USA
  - Entwickelt durch NSA: National Security Agency
  - Genormt durch NIST: National Institute of Standards and Technology
```

</h4></details></h4>

---

### &nbsp;&nbsp;&nbsp;🐍 Python: [Code Snippet](hashing.py)
<h3><details><summary>&nbsp;<b>📺 Videos</b></summary><h6>

- &nbsp; (06:02) [Hashing: The very Basics](https://www.youtube.com/watch?v=QZY3IjFBtFY)
- &nbsp; (09:32) [Hashing: Explained from Scratch](https://www.youtube.com/watch?v=pMM9cIAFAug)
- &nbsp; (05:05) [What 2^256 means for Cryptography](https://www.youtube.com/watch?v=S9JGmA5_unY)
- &nbsp; (02:36) [Why Hashing in Blockchain?](https://www.youtube.com/watch?v=2BldESGZKB8)
- &nbsp; (12:22) [What is a Hashfunction?](https://www.youtube.com/watch?v=tO3wHPkeMhE)
- &nbsp; (19:37) [Encryption vs. Hashing](https://www.youtube.com/watch?v=GI790E1JMgw)

</h6></details></h3>
<h3><details><summary>&nbsp;<b>📒 Weitere Quellen</b></summary><h6>

- &nbsp; [SHA-2 (Wikipedia)](https://en.wikipedia.org/wiki/SHA-2#Test_vectors)
- &nbsp; [NIST](https://csrc.nist.gov/Projects/hash-functions)
- &nbsp; [Hashing in Bitcoin](https://learnmeabitcoin.com/technical/cryptography/hash-function/)
- &nbsp; [SHA Vergleich](https://gist.github.com/cimdatapaw/89c4aa0fb9dc360de3cdfe870b3dd9a7)

</h6></details></h3>

---

<h3><details><summary>&nbsp;<b>⚙️ Anwendungsfälle</b></summary><h6>

```
Datensicherheit (z.B. Passwörter)
→ Speicherung von Hashwerten statt Klartext (Schutz bei Datenbank-Leaks)
→ Abgleich beim Login erfolgt nur über den Vergleich der Fingerabdrücke
─────────────────────────────────────────────────────────────────────────────────────────────
Datenintegrität (z.B. Verifikation von Zuständen)
→ Download-Prüfsummen: Sicherstellen, dass Dateien nicht korrumpiert sind
→ Erkennung von Übertragungsfehlern oder böswilligen Manipulationen
─────────────────────────────────────────────────────────────────────────────────────────────
Blockchain & Kryptowährungen (z.B. Validierbarkeit & Hash-Chaining)
→ Unveränderlichkeit: Verknüpfung von Blöcken durch kryptografische Ketten
→ Mining (Proof of Work): Suche nach speziellen Hashes zur Konsensfindung
─────────────────────────────────────────────────────────────────────────────────────────────
Effiziente Datenstrukturen (z.B. Hash-Tables)
→ Hash-Maps/Dictionaries: Blitzschnelles Auffinden von Daten in Tabellen
→ Deduplizierung: Identifizierung identischer Datenmengen ohne Vollvergleich
─────────────────────────────────────────────────────────────────────────────────────────────
Digitale Signaturen (z.B. signierte Commits in Github-Repositories)
→ Nachweis der Urheberschaft und Unversehrtheit von Dokumenten/Software
```

</h6></details></h3>

---

### 📋 Weitere Hashfunctions

<h4><details><summary>&nbsp;<b>SHA-512</b></summary><h4>

- &nbsp; [SHA-512 (PDF inkl. Logikschaltplan)](https://drive.google.com/file/d/1KEi4i8aD85Iyzt-60dKwJGDV_S8YETyd/view)
- &nbsp; [NIST](https://web.archive.org/web/20150315061807/http:/csrc.nist.gov/groups/STM/cavp/documents/shs/sha256-384-512.pdf#page=18)

</h4></details></h4>
<h4><details><summary>&nbsp;<b>RIPEMD160</b></summary><h4>

  - &nbsp;📺 (27:55) [Concepts (Zero to Hero)](https://www.youtube.com/watch?v=17p5Ci3cqZQ)
  - &nbsp;📺 (08:18) [Deep Dive (Details)](https://www.youtube.com/watch?v=muE0xIUNd78)
  - &nbsp;📺 (17:36) [Deep Dive (Collision Attack)](https://www.youtube.com/watch?v=3HKNGRaSIVw)
  - &nbsp;📺 (11:09) [Deep Dive with Code](https://www.youtube.com/watch?v=hIb9oKkWSao)
  - &nbsp;📗 [Online Generator](https://learnmeabitcoin.com/technical/cryptography/hash-function/#hash160)
  - &nbsp;📗 [Details](https://homes.esat.kuleuven.be/~bosselae/ripemd160.html)

</h4></details></h4>
<h4><details><summary>&nbsp;<b>SHA-3 (Keccak)</b></summary><h4>

- &nbsp; [SHA-3 (Keccak)](https://csrc.nist.gov/projects/hash-functions/sha-3-project)

</h4></details></h4>
<h4><details><summary>&nbsp;<b>BLAKE2 / BLAKE3</b></summary><h4>

- &nbsp; ... nicht Thema dieser Übersicht

</h4></details></h4>
<h4><details><summary>&nbsp;<b>Skein</b></summary><h4>

- &nbsp; ... nicht Thema dieser Übersicht

</h4></details></h4>

---

