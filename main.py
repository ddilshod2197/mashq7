todos = []

while True:
    print("\n1. Vazifa qo'shish")
    print("2. Ro'yxatni ko'rish")
    print("3. Vazifani o'chirish")
    print("4. Chiqish")
    
    tanlov = input("\nTanlang (1-4): ")
    
    if tanlov == "1":
        vazifa = input("Yangi vazifa kiriting: ")
        todos.append(vazifa)
        print("✅ Qo'shildi!")
        
    elif tanlov == "2":
        if todos:
            print("\nVazifalar ro'yxati:")
            for i, vazifa in enumerate(todos, 1):
                print(f"{i}. {vazifa}")
        else:
            print("Hozircha vazifa yo'q.")
            
    elif tanlov == "3":
        if todos:
            raqam = input("O'chirmoqchi bo'lgan vazifa raqami: ")
            try:
                index = int(raqam) - 1
                ochirilgan = todos.pop(index)
                print(f"🗑 O'chirildi: {ochirilgan}")
            except:
                print("Noto'g'ri raqam!")
        else:
            print("O'chiradigan vazifa yo'q.")
            
    elif tanlov == "4":
        print("Dastur tugadi. Yaxshi kun!")
        break
        
    else:
        print("Noto'g'ri tanlov, qayta urinib ko'ring.")
