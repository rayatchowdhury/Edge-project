from django.shortcuts import render

def chatbot_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        return "Hello there! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm a bot, so I don't have feelings, but I'm ready to assist you!"
    elif "time" in user_input:
        from datetime import datetime
        return f"The current time is {datetime.now().strftime('%H:%M:%S')}."
    elif "date" in user_input:
        from datetime import date
        return f"Today's date is {date.today().strftime('%Y-%m-%d')}."
    elif "name" in user_input:
        return "I am a simple chatbot created to help you."
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a great day!"
    else:
        return "I'm sorry, I don't understand that. Can you please rephrase?"

def chatbot_view(request):
    user_message = None
    bot_message = None
    if request.method == 'POST':
        user_message = request.POST.get('user_message', '')
        bot_message = chatbot_response(user_message)
    return render(request, 'chatbot/chatbot.html', {'user_message': user_message, 'bot_message': bot_message})