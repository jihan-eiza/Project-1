import random
import main

def start():
    while True:
        bentuk_goa = "|_|"
        goa_kosong = [bentuk_goa] * 5

        coco_position = random.randint (1, 5)

        goa = goa_kosong.copy()
        goa[coco_position - 1] = "|0_0|"

        goa_kosong = ' '.join(goa_kosong)
        goa = ' '.join(goa)
        
        print(f'Coba diperhatikan goa dibawah ini\n\n{goa_kosong}\n')

        pilihan_user = int(input("Menurut kamu di goa berapa coco berada? [1 / 2 / 3 / 4 / 5]: "))

        if pilihan_user == coco_position:
            print(f"{goa} \n Selamat Kamu Menang!")
        else:
            print(f"{goa} \n Maaf Kamu Kalah!")
                
        play_again = input("\n\napakah ingin melanjutkan gamenya lagi? [y/n]")
        if play_again == "n":
            main.menu()
    


if __name__ =='__main__':
    start()