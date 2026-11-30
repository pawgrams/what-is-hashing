#-------------------------------------------------------------------------------
# Hashlib und SHA256
#-------------------------------------------------------------------------------

from hashlib import sha256                                                      # built-in package für hashing 

def hashing(d: str):                                                            # helper function für hashing
    bin_hash = sha256(d.encode())                                               # sha256 hash als binaries
    return bin_hash.hexdigest()                                                 # sha256 hash als hex string

def BEISPIEL(i):                                                                # helper für konsolen trenner
    print(f"BEISPIEL {i}", "-"*140)                                             # print: beispiel id und trennlinie

#-------------------------------------------------------------------------------
BEISPIEL(1) # Kleine Änderung im Input führt zu starker Änderung im Output
#-------------------------------------------------------------------------------

data1 = "Hallo Welt. Ist es nicht ein schöner Tag, um zu hashen?"               # lange string
data2 = "Hallo Welt. Ist es nicht ein schöner Tag, um zu hashen? "              # nur ein leerzeichen mehr
print(1, hashing(data1))                                                        # hash zu data1
print(2, hashing(data2))                                                        # völlig anderer hash zu data2

#-------------------------------------------------------------------------------
BEISPIEL(2) # Langer Input führt trotzdem zu exakt 64 Zeichen im Output
#-------------------------------------------------------------------------------

data1 = data1 * 5000                                                            # 5000 mal satz aus data1
data2 = data1 + " "                                                             # nur ein leerzeichen mehr
print(1, hashing(data1))                                                        # 64 zeichen hash zu data1
print(2, hashing(data2))                                                        # völlig anderer 64 zeichen hash zu data2

#-------------------------------------------------------------------------------
BEISPIEL(3) # Kurzer Input führt trotzdem zu exakt 64 Zeichen im Output
#-------------------------------------------------------------------------------

data1 = "0"                                                                     # Zahl 0 als String
data2 = " "                                                                     # Nur ein Leerzeichen
print(1, hashing(data1))                                                        # 64 zeichen hash zu data1
print(2, hashing(data2))                                                        # völlig anderer 64 zeichen hash zu data2

#-------------------------------------------------------------------------------
BEISPIEL(4) # Gleicher Input führt zu gleichem Output
#-------------------------------------------------------------------------------

data1 = "deterministic"                                                         # bezeichnende String
data2 = data1                                                                   # gleiche String
print(1, hashing(data1))                                                        # 64 zeichen hash zu data1
print(2, hashing(data2))                                                        # output ist identisch


def BEISPIEL(name):                                                             # helper für konsolen trenner
    print(f"{name}", "-"*120)                                                   # print: beispiel id und trennlinie

################################################################################
BEISPIEL("HASH CHAIN") # Änderung eines Inputs, wirkt auf alle Folgehashes
################################################################################
# Jeweils vorherigen Hash mit dem jeweils aktuellem Item verbinden (hier:concat)
# Dann konkatentierte Daten wieder hashen, und so für alle Items weiterführen.
#-------------------------------------------------------------------------------
# index:       0         1         2          3          4          5        ...
# prinzip:   sha(0)  sha(h0+1)  sha(h1+2)  sha(h2+3)  sha(h3+4)  sha(h4+5)   ...
# Hash at:     h0        h1        h2         h3         h4         h5       ...
################################################################################

test1 = ["Data A", "Data B", "Data C", "Data D", "Data E", "Data F"]            # liste aus testdaten
test2 = ["Data A", "Data B", "data C", "Data D", "Data E", "Data F"]            # dito: aber etwas anders bei index 2

chain1, chain2 = [""], [""]                                                     # hashlisten mit leerer intial string

def chain_hash(chain: list, data: list):                                        # funktion für rehashing
    for i in range(len(data)):                                                  # loop über testdaten indizies
        hash = hashing(chain[-1] + data[i])                                     # hash aus concat: previous + current
        chain.append(hash)                                                      # hash zu hashliste hinzufügen
        if not chain[0]: chain.pop(0)                                           # leere initial string entfernen

chain_hash(chain1, test1)                                                       # hash-chaining: testdaten1
chain_hash(chain2, test2)                                                       # hash-chaining: testdaten2

for i in range(len(chain1)):                                                    # loop über hash indizies
    print(i, chain1[i], chain2[i], chain1[i] == chain2[i])                      # ergebnisse vergleichend printen


################################################################################
BEISPIEL("HASH TREE ") # Änderung eines Inputs wirkt auf alle Folgehashes
################################################################################
# Datensatz paarweite konkatenieren und Ergebnisse hashen
# Dann Hash-Ergebnisse paarweise hashen, und deren Hash-Ergebnisse hashen
# Diesen Hashprozess solange fortführen bis nur noch ein Hash übrig ist
# Hinweis: Bei ungerader Anzahl wird einzelner Wert verbunden und gehasht
#-------------------------------------------------------------------------------
# Bitcoin Core (Merkle Tree)
# https://github.com/bitcoin/bitcoin/blob/22bde74d1d8f861323eabb8dc60401bbf1226544/src/consensus/merkle.cpp
################################################################################

test1 = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N"]  # liste mit testdaten
test2 = ["A", "b", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N"]  # dito aber anders bei index 1

def build_tree(test):                                                           # baut liste aus listen mit hashes
    tree = [test]                                                               # liste aus listen mit hashes (index = hierarchietiefe)
    while len(tree[-1]) > 1:                                                    # solange loopen bis nur ein hash übrig
        hashes = []                                                             # liste, um hashes für aktuelle hierarchietiefe zu sammeln
        for i in range(0, len(tree[-1]), 2):                                    # loop mit schrittweite 2: für paarweises hashing
            try: hash = hashing(tree[-1][i] + tree[-1][i+1])                    # hash aus aktuellem und und nächstem item bilden
            except: hash = hashing(tree[-1][i] + tree[-1][i])                   # falls ungerade itemanzahl: self-hash des letzten items
            snippet = hash[:4]+".."+hash[-4:]                                   # hash snippet um platz in konsole zu sparen
            hashes.append(snippet)                                              # hash aus aktuellem paar zu aktueller hierarchietiefe fügen
        tree.append(hashes)                                                     # ferige hashliste aktueller hierarchietiefe zu tree fügen
        print(len(tree)-1, tree[-1])                                            # hashes aus aktueller hierarchietiefe printen 
    return tree                                                                 # fertigen tree returnen

tree1 = build_tree(test1)                                                       # hashtree liste für testdaten1 bauen
print("-"*100)
tree2 = build_tree(test2)                                                       # hashtree liste für testdaten2 bauen

#-------------------------------------------------------------------------------
# Hash-Tree visualisieren (Plot Code ist KI-generiert)
#-------------------------------------------------------------------------------
import matplotlib.pyplot as plt
def _plot(tree):
    c, b = 'lightgray', 'round,pad=0.4'
    plt.figure(figsize=(10, 6))
    for lvl, nodes in enumerate(tree):
        y = -lvl
        xpos = [(i -(len(nodes)-1)/2) *(2**lvl) for i in range(len(nodes))]
        for i, content in enumerate(nodes):
            plt.text(xpos[i], y, content, 
                bbox=dict(boxstyle=b, fc=c, ec='black', alpha=0.8),
                ha='center', va='center', family='monospace', fontsize=9
            )
            if lvl < len(tree) - 1:
                parent_x = ((i//2) -(len(tree[lvl+1])-1) /2) *(2**(lvl+1))
                plt.plot([xpos[i],parent_x], [y,y-0.9], 'k-', alpha=0.3, lw=1)

    plt.axis('off'); plt.title("Hash Tree", pad=10)
    plt.tight_layout(); plt.show()

_plot(tree1)
_plot(tree2)

#-------------------------------------------------------------------------------
# FAZIT:
#-------------------------------------------------------------------------------
# Hashroot ist auch hier bei Änderung nur eines Datenpunktes völlig anders
# Tree könnte schneller berechnet werden (Performanz)
# da innerhalb einer Hierarchiestufe jeweils parallelisiert werden kann
# Binaries hashes ist viel schneller (strings sind langsam)
#-------------------------------------------------------------------------------




