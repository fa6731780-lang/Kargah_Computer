'''بازی حدس کلمه
لیستی از کلمات داریم که به صورت رندوم یکی را انتخاب میکنیم
و کاربر باید کلمه مورد نظر را حدس بزند
به تعداد حروف کلمه هم فرصت دارد که کلمه را حدس بزند
به تعداد کلمات حدس نزدهشده خط تیره میذاریم
پس از حدس درست بودن حرف خط تیره را برمیداریم'''

# 1) List of names
# 2) Select a name randomly
# 3) get user char
# 4) check => show feedback
# 5) guess > 0 => win/lose
# پیام خوش آمد گویی و شروع بازی
print("Welcome to the Hang Man Game! \nThe game choice a Name find the name:")

import random
#لیست اسامی
names = ['Ali', 'Alireza', 'Mohammad', 'Mahmoud', 'Majid', 'Asal', 'Hasan', 'Vahid', 'Amir', 'Zahra']
#انتخاب تصادفی اسم با کوچک شدن همه کاراکترها
selected_name = random.choice(names).lower()
#تعداد فرصت ها= به تعداد حروف اسم انتخاب شده
guess_count = len(selected_name)
#تبدیل کاراتر ها به خط تیره
guessed_list = ['-'] * len(selected_name)
#امتیاز دهی اولیه
score = 0

while guess_count > 0:
    # نمایش خط تیره‌ها (هر بار قبل از گرفتن حرف)
    print(" ".join(guessed_list))
    #گرفتن کاراکتر از کاربر و تبدیل به حرف کوچک
    guessed_char = input('Enter a char: \n').lower()
    #بررسی اینکه ورودی فقط حرف باشد(نه عدد یا نماد) و دقیقا یک کاراکتر باشد
    if guessed_char.isalpha() and len(guessed_char) == 1:
        #شرط وجود داشتن حرف در کلمه
        if guessed_char in selected_name:
            #شرط تکراری وارد نشدن کاراکتر در کلمه
            if guessed_char in guessed_list:
                print("You had guessed this character before, try a new character")
            #در غیر این صورت حدس جدید و درست است
            else:
                #هم اندیس و هم کراکتر موجود در اسم انتخاب شده رو به ما میده
                for idx, char in enumerate(selected_name):
                    #اگر کاراکتر وارد شده با کاراکتر داخل اسم برابر بود
                    if char == guessed_char:
                        #جایگاه کاراکتر در اسم با خط تیره همان جایگاه عوض میشود
                        guessed_list[idx] = guessed_char
                # اگر درست بود 7 امتیاز به امتیاز ها اضافه میشود        
                score += 7
                print(f"Perfect! +7 => score: {score}")
                #شرط پیدا شدن کامل اسم انتخاب شده توسط بازی
                if "-" not in guessed_list:
                    #نمایش اسم کامل 
                    print(" ".join(guessed_list))
                    #پیام برد و دادن امتیاز کاربر
                    print(f"You won! Final score: {score}")
                    #شرط خروج از حلقه
                    break
        #حدس غلط کاراکتر وارد شده            
        else:
            #کم شدن یک فرصت بازیکن 
            guess_count -= 1
            #کم شدن امتیاز بازیکن
            score -= 3
            print(f"Wrong! -3 => score: {score} | remaining guesses: {guess_count}")
            #شرط باخت کاربر
            if score < 0:
                print(f"You lost! Your score is negative. The word was: {selected_name}")
                #شرط خروج از حلقه
                break
    #واگر نه اگر ورودی نامعتبر بود(عد,نماد,فاصله یا بیش از یک حرف)        
    else:
        print("Please enter a valid single character.")
#چاپ پیام باخت و نمایش کلمه درست
else:
    print(f"You lost! No guesses left. The word was: {selected_name}")