"""Assemble InputGatedEvidence.md from the hand-written sections and the generated parts."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)

def read(name):
    return open(os.path.join(HERE, name), encoding='utf-8').read()

def main():
    parts = [read('s00_front.md')]
    protocol = read('s01_protocol.md').replace('{{PROVENANCE}}', read('provenance.md')).replace(
        '{{CHASE_TABLE}}', read('chase_table.md'))
    parts.append(protocol)
    tree_block = open(os.path.join(RUN, 'tree.md'), encoding='utf-8').read()
    tree_block = tree_block.split('```text', 1)[1].split('```', 1)[0].strip('\n')
    parts.append(read('s02_tree.md').replace('{{TREE}}', tree_block))
    parts.append(read('s03_narrative.md'))
    parts.append(read('s04_worklist.md'))
    parts.append(read('s05_intro.md') + read('paper_table.md'))
    parts.append(read('s06_bib.md').replace('{{BIBTEX}}', read('bibtex.md').rstrip('\n')))
    doc = '\n'.join(p.rstrip('\n') + '\n' for p in parts)
    out = os.path.join(RUN, 'InputGatedEvidence.md')
    open(out, 'w', encoding='utf-8').write(doc)
    print('wrote', out, len(doc), 'bytes')

if __name__ == '__main__':
    main()
