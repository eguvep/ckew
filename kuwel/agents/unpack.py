python3 - << 'EOF'
import json, pathlib

data = json.load(open('agents.json', encoding='utf-8'))
for filename, content in data.items():
    pathlib.Path(filename).write_text(content, encoding='utf-8')
    print(f'wrote {filename}')
EOF
