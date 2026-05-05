import json, os, sys, re
sys.stdout.reconfigure(encoding='utf-8')

def extract_header(filepath):
    """Extract key metadata from judgment text file header and first pages"""
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()
        lines = text.split('\n')
    
    # Get filename metadata
    header_line = lines[1] if len(lines) > 1 else ''
    total_lines = len(lines)
    
    # Find large numbers (potential judgment amounts)
    large_nums = []
    for m in re.finditer(r'[\d,]{8,}', text):
        val = m.group().replace(',', '')
        try:
            n = int(val)
            if n > 100000000:  # > 100M
                large_nums.append((n, m.group()))
        except:
            pass
    
    # Get first 200 lines for party/case info
    first_lines = '\n'.join(lines[:min(200, total_lines)])
    
    return {
        'header': header_line.strip(),
        'total_lines': total_lines,
        'large_numbers': sorted(set([(n, s) for n, s in large_nums]), reverse=True)[:15],
        'first_200': first_lines
    }

# Process P050-P059
for pid in range(50, 60):
    fname = f'P0{pid}_judgment.txt'
    fpath = os.path.join('txt', fname)
    if os.path.exists(fpath):
        info = extract_header(fpath)
        print(f"\n{'='*60}")
        print(f"=== {fname} ({info['total_lines']} lines) ===")
        print(f"Header: {info['header']}")
        print(f"Large numbers (top 10):")
        for n, s in info['large_numbers'][:10]:
            print(f"  {s} ({n:,})")
    else:
        print(f"\n{fname}: NOT FOUND")
