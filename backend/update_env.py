import os
import sys

# Usage: DEEPSEEK_API_KEY=your-openrouter-key python update_env.py
key = os.environ.get('DEEPSEEK_API_KEY') or (sys.argv[1] if len(sys.argv) > 1 else None)
if not key:
    sys.exit('Set DEEPSEEK_API_KEY in your shell or pass the key as the first argument.')

env_path = os.path.join('backend', '.env')
new_key = 'DEEPSEEK_API_KEY=' + key

if os.path.exists(env_path):
    with open(env_path, 'r') as f:
        lines = f.readlines()
    
    with open(env_path, 'w') as f:
        found = False
        for line in lines:
            if line.startswith('DEEPSEEK_API_KEY='):
                f.write(new_key + '\n')
                found = True
            else:
                f.write(line)
        if not found:
            f.write('\n' + new_key + '\n')
    print(f"Updated {env_path}")
else:
    with open(env_path, 'w') as f:
        f.write(new_key + '\n')
    print(f"Created {env_path}")
