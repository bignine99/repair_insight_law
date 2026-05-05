import re

NGINX_FILE = '/etc/nginx/sites-enabled/ninetynine'

with open(NGINX_FILE, 'r') as f:
    content = f.read()

# Check if repair-law proxy already exists
if 'repair-law' in content:
    print('repair-law proxy already configured, skipping.')
else:
    # Insert before the last 'location / {' block in the main HTTPS server
    # Find the safetron block and add after it
    insert_block = """
    # -- Repair Insight Law RAG Dashboard (added 2026-05-04) --
    location = /repair-law {
        return 301 /repair-law/;
    }

    location /repair-law/ {
        proxy_pass http://localhost:8501/;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 120s;
        proxy_send_timeout 120s;
        client_max_body_size 10M;
    }

"""
    # Insert before '# -- Static file downloads'
    marker = '# -- Static file downloads'
    if marker in content:
        content = content.replace(marker, insert_block + '    ' + marker)
    else:
        # Fallback: insert before the generic location / block
        # Find the last "location / {" in the HTTPS server block
        content = content.replace(
            "    location / {\n        proxy_pass http://localhost:3000;",
            insert_block + "    location / {\n        proxy_pass http://localhost:3000;"
        )

    with open(NGINX_FILE, 'w') as f:
        f.write(content)
    
    print('repair-law proxy block inserted successfully.')

# Verify
with open(NGINX_FILE, 'r') as f:
    for i, line in enumerate(f):
        if 'repair-law' in line.lower():
            print(f'  Line {i+1}: {line.rstrip()}')
