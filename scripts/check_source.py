#!/usr/bin/env python3
"""Read-only identity check for a local CureCoin clone; no harness execution."""
import subprocess
import sys

BASE = 'a3eb106715638e316eb03af383dc27aad2e89536'
ASSESS = 'a8ac58f15f3574cce5c4a88d67a8e7d95a46fc58'
EXPECTED = {BASE:'fed743db72bbc8b4c63d07d098885176e85a442d',
            ASSESS:'2998954575080063ad8add9ada8463bc1d66a3d3'}

def check(path):
    def git(*args):
        return subprocess.check_output(['git','-C',path,*args], text=True).strip()
    for commit,tree in EXPECTED.items():
        if git('rev-parse',commit+'^{commit}')!=commit or git('rev-parse',commit+'^{tree}')!=tree:
            raise ValueError('source identity mismatch')
    changes=git('diff','--name-status','--no-renames',BASE,ASSESS).splitlines()
    if not changes:
        raise ValueError('missing evidence additions')
    for row in changes:
        status,name=row.split('\t',1)
        if status!='A' or not (name=='RLT-DSC-001-SOURCE-ASSESSMENT.md' or name.startswith('rlt-dsc-001/')):
            raise ValueError('unexpected baseline change: '+row)
    if git('cat-file','-t',ASSESS+':RLT-DSC-001-SOURCE-ASSESSMENT.md')!='blob':
        raise ValueError('missing report')
    print('SOURCE IDENTITY PASS; harness reproduction and correspondence NOT checked')

if __name__=='__main__':
    if len(sys.argv)!=2:
        sys.exit('usage: python3 scripts/check_source.py /path/to/CurecoinSource')
    check(sys.argv[1])
