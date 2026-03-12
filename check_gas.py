with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i in range(472, 482):
    print(i+1, repr(lines[i]))
