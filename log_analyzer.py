def read_log(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read().splitlines()
    

print("Анализатор логов, v0.0.1")
print(read_log('log.txt'))