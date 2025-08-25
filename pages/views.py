import random
from django.shortcuts import render

def home(request):
    choices = ['rock', 'paper', 'scissors']
    user_choice = None
    computer_choice = None
    result_message = ""

    if request.method == "POST":
        user_choice = request.POST.get("choice")
        computer_choice = random.choice(choices)

        if user_choice == computer_choice:
            result_message = "🔁 تعادل!"
        elif (
            (user_choice == 'rock' and computer_choice == 'scissors') or
            (user_choice == 'scissors' and computer_choice == 'paper') or
            (user_choice == 'paper' and computer_choice == 'rock')
        ):
            result_message = "🎉 فزت!"
        else:
            result_message = "😢 خسرت!"

    return render(request, 'pages/home.html', {
        'user_choice': user_choice,
        'computer_choice': computer_choice,
        'result_message': result_message
    })












# from django.shortcuts import render
# import random

# def home(request):
#     message = ""
#     correct_number = 5  # يمكنك استخدام random.randint(1, 10) لجعل الرقم عشوائي
#     user_guess = None

#     if request.method == "POST":
#         try:
#             user_guess = int(request.POST.get("guess"))
#             if user_guess == correct_number:
#                 message = "<strong style='color:green;'>✔️ صحيح! أحسنت!</strong>"
#             elif user_guess < correct_number:
#                 message = "🔼 الرقم أكبر من " + str(user_guess)
#             else:
#                 message = "🔽 الرقم أصغر من " + str(user_guess)
#         except:
#             message = "<span style='color:red;'>⚠️ أدخل رقمًا صحيحًا!</span>"

#     return render(request, 'pages/home.html', {
#         'message': message,
#         'guess': user_guess
#     })

