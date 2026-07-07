from pathlib import Path
p = Path('main.py')
lines = p.read_text().splitlines()
start = next((i for i, line in enumerate(lines) if 'choice = input(' in line), None)
if start is None:
    raise SystemExit('choice line not found')
for j in range(start + 1, len(lines)):
    if lines[j] != '':
        lines[j] = '    ' + lines[j]
p.write_text('\n'.join(lines) + '\n')
print('Indented from line', start + 2, 'to end')
