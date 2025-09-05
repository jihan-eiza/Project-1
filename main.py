from libs import welcome_message, exit_program
from games import coco
from tools import warung

def menu():
    user_option = int(input(f'menu program:\n1. Games COCO\n2. Warung Mini\n3. Keluar program\n\nsilahkan pilih: '))
    
    if user_option == 1:
        coco.start()
    elif user_option == 2:
        warung.start()
    elif user_option == 3:
        exit_program()
    else:
        print('hanya boleh pilih yang tersedia di menu!')
        
        
def main():
    welcome_message()
    menu()
    
if __name__ =='__main__':
    main()
