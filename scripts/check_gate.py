#!/usr/bin/env python3
"""Fail closed: model success is not full claim acceptance."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--source', help='local CureCoin clone containing both pinned commits')
args=parser.parse_args()
subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],cwd=ROOT,check=True)
actual=json.loads(subprocess.check_output([sys.executable,'scripts/check_model.py'],cwd=ROOT))
expected=json.loads((ROOT/'research/dsc-001/model-results.json').read_text())
if actual!=expected:
    sys.exit('MODEL FAIL: results mismatch')
registry=json.loads((ROOT/'claims/registry.json').read_text())
ids={'DSC-V1','DSC-V2','DSC-V3','DSC-V4','DSC-V5','DSC-SUS-01','DSC-SUS-02'}
claims=registry['claims']
if len(claims)!=len(ids) or {c['id'] for c in claims}!=ids or any(c['status']!='proposed' or c['accepted_evidence'] for c in claims):
    sys.exit('REGISTRY FAIL: unexpected claim state')
print('MODEL AND PROVISIONAL REGISTRY PASS',flush=True)
if args.source:
    subprocess.run([sys.executable,str(ROOT/'scripts/check_source.py'),args.source],check=True)
else:
    print('SOURCE IDENTITY NOT RUN',flush=True)
print('FULL ACCEPTANCE PENDING: source harness reproduction, correspondence, proofs and external evidence outstanding',flush=True)
sys.exit(2)
