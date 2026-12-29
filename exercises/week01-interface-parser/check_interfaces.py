def parse_interfaces(filename):
    """
    Check the given text files.
    Returns a list of up interfaces, down interfaces
    and the reason any interface needs attantion.
    """
    up_row = []
    down_row = []
    up_row_list = ''
    down_row_list = ''

    with open(filename, 'r') as f:
        lines = f.readlines()
        for row in lines[1:]:
            parts = row.split()
            if len(parts) < 6:
                continue
            if parts[4] == 'up' and parts[5] == 'up':
                up_row.append(row)
                up_row_list = ''.join(up_row)
            else:
                down_row.append(row)
                down_row_list = ''.join(down_row)
    return up_row_list, down_row_list, up_row, down_row

user_file = input("Enter the file name: ")
up_row_list, down_row_list, up_row, down_row = parse_interfaces(user_file)
admin_row = []
attention_row = []
admin_row_list = ''

print('Up interfaces:')
print(up_row_list)
print('\n')
print('Down interfaces:')
print(down_row_list)
print('\n')
print(f'{len(down_row)} of {len(up_row) + len(down_row)} interfaces need attention:')
for row in down_row:
    parts = row.split()
    if 'administratively' in parts[4]:
        print(f'{parts[0]} as admin down')
    else:
        print(f'{parts[0]} as {parts[4]}/{parts[5]}')

