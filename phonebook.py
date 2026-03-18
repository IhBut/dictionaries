def show(phonebook):
    answer = ''
    for key in phonebook.keys():
        answer += f'{key}: {phonebook[key]} \n'
        # print(f"{key}: {phonebook[key]}")
    return answer

phonebook = { 'a':1}
commands = {
    'add': lambda: phonebook.update({input('name \n'): input('number \n')}),
    'delete': lambda : phonebook.pop(input('name \n')),
    # 'end': lambda: running = False,
    'search': lambda: phonebook.get(input('name \n')),
    'show':lambda: print(show(phonebook)),
}

running = True
while running:
    command = input('function(add/delete/end/search/show) \n'
    if command == 'end':
        running = False
    commands[command]()
    # commands['add']