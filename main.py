#DATA FUNCTIONS

# abort function and go back to main menu

def input_option(prompt):
    user_input = input(prompt)
    if user_input == "0":
        return None
    return user_input


#collect and validate data

def get_name():
    while True:
        name = input_option('Enter name: ')
        if name is None:
            return
        if not name:
            print('Name is required!')
            continue
        if name.isdigit():
            print('Name must containe letters')
            continue
        name_formatted = name.lower().strip()
        return name_formatted


def get_phone():
    while True:
        phone = input_option('Enter phone number: ')
        if phone is None:
            return
        if not phone:
            print('Phone number is required!')
            continue
        if len(phone) != 12 or not phone.isdigit():
            print('Phone umber must contain exactly 12 integers. Please try again!')
            continue
        phone_formatted = phone.strip()
        return phone_formatted


def get_email():
    while True:
        email = input_option('Enter email: ')
        if email is None:
            return
        if not email:
            print('Email is required! ')
            continue
        if '@' not in email or '.' not in email:
            print('Email must contain "@" and "."')
            continue
        email_formatted = email.lower().strip()
        return email_formatted


#open file for reading -> get contact_list

def open_contacts_to_read(parse_to_fuction):
    with open('contacts.txt', 'r', encoding='UTF-8') as file:
        contacts_list = parse_to_fuction(file)
    return contacts_list


def parse_contacts_to_dict(source):
    contacts = source.readlines()
    contacts_list = []
    for contact in contacts:
        name, phone, email = contact.strip().split(' | ')
        contact = {'name': name, 'phone': phone , 'email': email}
        contacts_list.append(contact)
    return contacts_list


def parce_contact_to_sorted_list(file):
    contacts_list = []
    for line in file:
        contacts_list.append(line.strip('\n'))
    sorted_list = sorted(contacts_list)
    return sorted_list


#open file for rewriting -> get updated contacts list

def open_contacts_to_rewrite(updated_contacts_list):
    with open('contacts.txt', 'w', encoding='UTF-8') as file:
        for x in updated_contacts_list:
            file.write(f'{x["name"]} | {x["phone"]} | {x["email"]}\n')


#check for duplicates

def is_duplicate(field, value, contacts_list):
    return any(contact[field] == value for contact in contacts_list)


def is_duplicate_cycle(field, get_function, contacts_list):
    while True:
        data = get_function()
        if is_duplicate(field, data, contacts_list):
            print(f'Contact with this {field} already exists')
        else:
            break
    return data


#create new contact

def add_cont_to_file(data):
    with open('contacts.txt', 'a', encoding='UTF-8') as phone_book:
        contact = phone_book.write(data)
    return contact


def add_contact():
    contacts_list = open_contacts_to_read(parse_contacts_to_dict)

    name = is_duplicate_cycle('name', get_name, contacts_list)
    if name is None:
        return
    phone = is_duplicate_cycle('phone', get_phone, contacts_list)
    if phone is None:
        return

    email = get_email()
    if email is None:
        return


    contact = f'{name} | {phone} | {email}\n'

    add_cont_to_file(contact)
    print('New contact created successfully!')
    return contact


#find contact


def define_search_by(data):
    if data.isdigit():
        search_by = 'phone'
    else:
        search_by = 'name'
    return search_by


def format_data(search_by, data):
    if search_by == 'phone':
        data_for_search = data.strip()
    else:
        data_for_search = data.lower().strip()
    return data_for_search


def search(search_by, data_for_search, contacts_list):
    for contact in contacts_list:
        if contact.get(search_by) == data_for_search: 
            return contact
    return None


def show_contact_formatted(contact):
    contact_line = f'{contact["name"].capitalize()} | {contact["phone"]} | {contact["email"]}'
    print(contact_line)


def find_contact():
    data = input_option('Enter name or phone number: ')
    if data is None:
        return
    
    search_by = define_search_by(data)
    data_formatted = format_data(search_by, data)
    contacts_list = open_contacts_to_read(parse_contacts_to_dict)
    contact = search(search_by, data_formatted, contacts_list)

    if contact is None:
        print('Contact was not found!')
        return None
    
    show_contact_formatted(contact)
    return contact


#delete contact

def delete_contact():
    contacts_list = open_contacts_to_read(parse_contacts_to_dict)
    contact = find_contact()
    if contact:
        is_confirmed = input_option('Are you sure you want to delete this contact? Y/N: ')
        if is_confirmed == "Y":
            updated_contacts_list = [x for x in contacts_list if x['name'] != contact['name']]
            open_contacts_to_rewrite(updated_contacts_list)
            print(f'Contact {contact["name"]} was successfully deleted')
            return updated_contacts_list
        if is_confirmed == "N":
            print('Operation aborted')
            return
        print('Wrong input. Operation aborted.')
        return
    return


#update contact

def update_contact():
    contacts_list = open_contacts_to_read(parse_contacts_to_dict)
    contact = find_contact()

    if not contact:
        return 'Contact was not found'
    
    for x in contacts_list: 
        if x['name'] == contact['name']:
            name = is_duplicate_cycle('name', get_name, contacts_list)
            if name is None:
                return
            phone = is_duplicate_cycle('phone', get_phone, contacts_list)
            if phone is None:
                return
            email = get_email()
            if email is None:
                return
            x.update({'name': name, 'phone': phone, 'email': email})

    open_contacts_to_rewrite(contacts_list)

    print(f'Contact {contact["name"]} was successfully updated')
    return contacts_list


#show all contacts

def print_contacts_list(sorted_list):
    for x in sorted_list:
        print(x)


def show_contacts():
    sorted_list = open_contacts_to_read(parce_contact_to_sorted_list)
    print_contacts_list(sorted_list)



#MAIN APP FUNCTIONS

def greeting():
    user_name = input('Please enter your name: ')
    print(f"Hello, {user_name}! I'm Contact Book App. I have no body, so all interactions are gonna happen here in terminal. Don't worry, it's easy to figure out. I hope you'll find me useful.")
    return user_name


def offer_options():
    print("Here is what I can do for you: 1 - Show all contacts; 2 - Add new contact; 3 - Find contact; 4 - Update contact; 5 - Delete contact; 6 - EXIT; 0 - Back to this menu anytime")
    option = input("Enter the number of option you want to choose: ")
    return option

def main_menu(option):
    match option:
        case '1':
            show_contacts()
        case '2':
            add_contact()
        case '3':
            find_contact()
        case '4':
            update_contact()
        case '5': 
            delete_contact()
        case _:
            print('Wrong input. Try again.')


def exiting(username):
    is_confirmed = input_option('You chose the option for exiting the App. Type Y to proceed and exit. Type N to choose another option : ')
    if is_confirmed == "Y":
        goodbye(username)
        return True
    return False


def goodbye(user_name):
    print(f"Thank you for interaction, {user_name}. Come back any time!")


def app():
    try:
        user_name = greeting()
        while True:
            option = offer_options()
            if option == '6':
                if exiting(user_name):
                    break
            else:
                main_menu(option)
    except KeyboardInterrupt:
        print(' User closed the programm...')


#Running

app()