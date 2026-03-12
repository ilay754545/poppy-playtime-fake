with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the bad comment block and replace it
old = (
    '/* \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550'
    '\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550'
    '\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550'
    '\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\n'
    '   CHAPTER 4 \u2014 The Deep Below\n'
    '   Layout (top-down, Z+south):\n'
    '   A) Entry Shaft       cx=0,   cz=0,   w=14, d=14\n'
    '   B) West Tunnel       cx=-18, cz=10,  w=8,  d=24\n'
    '   C) East Tunnel       cx=18,  cz=10,  w=8,  d=24\n'
    '   D) Central Vault     cx=0,   cz=32,  w=30, d=24\n'
    '   E) North Catacomb    cx=-20, cz=52,  w=14, d=16\n'
    '   F) South Catacomb    cx=20,  cz=52,  w=14, d=16\n'
    '   G) Core Corridor     cx=0,   cz=66,  w=10, d=18\n'
    '   H) Core Chamber      cx=0,   cz=90,  w=40, d=32  \u2190 BOSS ARENA\n'
    '\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550'
    '\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550'
    '\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550'
    '\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550 */'
)

new_comment = (
    '/* ---------------------------------------------------------------\n'
    '   CHAPTER 4 - The Deep Below\n'
    '   Layout (top-down, Z+south):\n'
    '   A) Entry Shaft       cx=0,   cz=0,   w=14, d=14\n'
    '   B) West Tunnel       cx=-18, cz=10,  w=8,  d=24\n'
    '   C) East Tunnel       cx=18,  cz=10,  w=8,  d=24\n'
    '   D) Central Vault     cx=0,   cz=32,  w=30, d=24\n'
    '   E) North Catacomb    cx=-20, cz=52,  w=14, d=16\n'
    '   F) South Catacomb    cx=20,  cz=52,  w=14, d=16\n'
    '   G) Core Corridor     cx=0,   cz=66,  w=10, d=18\n'
    '   H) Core Chamber      cx=0,   cz=90,  w=40, d=32  <- BOSS ARENA\n'
    '--------------------------------------------------------------- */'
)

if old in content:
    content = content.replace(old, new_comment)
    print('Replaced comment OK')
else:
    # Try a simpler search
    idx = content.find('CHAPTER 4')
    if idx >= 0:
        # Find the block start and end
        start = content.rfind('/*', 0, idx)
        end = content.find('*/', idx) + 2
        if start >= 0 and end > 2:
            content = content[:start] + new_comment + content[end:]
            print('Replaced by index OK')
        else:
            print('Could not find block bounds')
    else:
        print('CHAPTER 4 not found at all')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
print('Done')
