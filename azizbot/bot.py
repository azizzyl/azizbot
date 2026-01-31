print("Merhaba! Ben Azizbot.")

first_name= input("Adınız nedir? ").strip()
last_name= input("Soyadınız nedir? ").strip()
print ("Memnun oldum, " + first_name + " " + last_name + "!")
print("Azizbot: Bugün nasılsınız?")      
while True:
    mesaj = input(first_name + ": ").lower()
    if mesaj == "iyi":
        print("Azizbot: Çok güzel! İyi olduğuna sevindim.")
        print("Bugün ne yapıyorsun?")

    elif mesaj == "kötü":
        print("Azizbot: Üzüldüm.")
        print("Azizbot: İstersen anlatabilirsin.")

    elif mesaj == "ne yapıyorsun?":
        print("Azizbot: Seninle sohbet ediyorum!")
        print("Azizbot: Sen ne yapıyorsun?")

    elif mesaj == "çık":
        print("Azizbot: Görüşürüz, " + first_name + "!")
        break
    else:
        print("Azizbot: Hmm anladım.")
        print("Azizbot: Biraz daha anlatır mısın?")


    
