"""Run all references or check one student command, e.g. python check.py A python a.py."""
import subprocess
import sys
from pathlib import Path

cases = {
    'A': [
        ('7 4\n-2 4 4 4 6 8 9', '4'),
        ('1 -2\n-2', '1'),
        ('2 0\n1 2', '-1'),
        ('3 4\n1 3 5', '-1'),
        ('2 9\n1 2', '-1'),
        ('100000 7\n' + '7 ' * 99999 + '7', '100000')],
    'B': [
        ('5 4\n1 3\n2 3\n3 4\n2 5', '3'),
        ('3 0', '1'),
        ('1 1\n1 1', '-1'),
        ('4 3\n1 2\n3 4\n4 3', '-1'),
        ('4 4\n1 4\n2 3\n3 4\n3 4', '3'),
        ('100000 200000\n' + '1 2\n' * 100001 +
         '\n'.join(f'{i} {i+1}' for i in range(1, 100000)), '100000')],
    'C': [
        ('4 7\n7 12\n3 6\n2 6\n5 5', '12 5'),
        ('1 6\n2 5', '5 2'),
        ('1 1\n2 5', '0 0'),
        ('2 4\n2 5\n2 5', '10 4'),
        ('3 6\n4 7\n3 5\n3 5', '10 6'),
        ('500 10000\n' + '1 1000000\n' * 500, '500000000 500')]
}

if len(sys.argv) > 1 and (len(sys.argv) < 3 or sys.argv[1] not in cases):
    sys.exit('Usage: python check.py [A|B|C command ...]')
failed = 0
for task in sys.argv[1:2] or cases:
    command = sys.argv[2:] or [sys.executable, str(Path(__file__).with_name('reference.py')), task]
    for i, (data, expected) in enumerate(cases[task], 1):
        try:
            result = subprocess.run(command, input=data.rstrip() + '\n', text=True,
                                    capture_output=True, timeout=8)
            if result.returncode == 0 and result.stdout.split() == expected.split():
                print(task, i, 'OK')
                continue
            print(task, i, 'expected', expected, 'got', result.stdout[:100], result.stderr[:200])
        except subprocess.TimeoutExpired:
            print(task, i, 'timeout')
        failed += 1
sys.exit(bool(failed))
