import random

eng_words = ['Hi', 'Bye', 'Task', 'Program']
tr_words = ['Merhaba', 'Hoşça kalın', 'Görev', 'Program']

mode = input("Bir mod seçin: Yeni kelimeler eklemek için 0, çeviri yapmak için 1: \n")
while ((mode != '0') and (mode != '1')):
    mode = input("Geçersiz sembol! Sadece 0 veya 1 yazın (Yeni kelimeler eklemek için 0, çeviri yapmak için 1) \n")

if mode == "1":
    print("Çevirmek istediğiniz kelimeyi yazın (Çıkmak için 'q' yazın):")
    print("Yazdığınız kelimenin ilk harfi büyük sonrakilr ise küçük harflerle yazın")
    print("Kelimeler:Hi,Bye,Task,Program")
    while True:
        user_input = input("İngilizce kelime: ")
        
        if user_input == 'q':
            break
            
        if user_input in eng_words:
            # Kelimenin kaçıncı sırada olduğunu buluyoruz
            index = eng_words.index(user_input)
            # Aynı sıradaki Türkçe karşılığını yazdırıyoruz
            print("Türkçe karşılığı: " + tr_words[index])
        else:
            print("Bu kelime sözlükte yok.")
else:
    word = input("İngilizce bir kelime yazın: ")
    translate = input("Kelimenin tercümesini yazın: ")
    if len(word) > 0 and len(translate) > 0:
        eng_words.append(word)
        tr_words.append(translate)
        print("Kelime başarıyla eklendi!")
