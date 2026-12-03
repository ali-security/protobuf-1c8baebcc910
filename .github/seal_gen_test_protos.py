"""Generate the _pb2 module of upstream's self_recursive.proto test fixture.

message_test.TestRecursiveGroup (from upstream v25.8, the CVE-2025-4565 fix)
imports self_recursive_pb2. Upstream registers the proto in
python/build_targets.bzl; 3.20.3 builds with setup.py, whose
GenerateUnittestProtos list predates it. setup.py ships in the sdist, so the
fixture is generated here (by the workflow, before each test run) instead of
editing the shipped setup.py. protoc is located the same way setup.py does.
Run from python/.
"""
import os
import shutil
import subprocess
import sys

SOURCES = ['google/protobuf/internal/self_recursive.proto']

protoc = None
if 'PROTOC' in os.environ and os.path.exists(os.environ['PROTOC']):
  protoc = os.environ['PROTOC']
else:
  for candidate in ('../src/protoc', '../src/protoc.exe'):
    if os.path.exists(candidate):
      protoc = candidate
      break
  else:
    protoc = shutil.which('protoc')
if not protoc:
  sys.exit('protoc not found')

for source in SOURCES:
  print('Generating %s with %s' % (source.replace('.proto', '_pb2.py'), protoc))
  subprocess.check_call([protoc, '-I../src', '-I.', '--python_out=.', source])
