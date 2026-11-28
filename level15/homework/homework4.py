# 4) მომხმარებელს შემოატანინე პაროლი. თუ პაროლი ცარიელია, დაბეჭდე "Password is empty". თუ პაროლი "python123"-ის ტოლია, დაბეჭდე "Correct password". სხვა შემთხვევაში დაბეჭდე "Wrong password".
password = input('type your password: ')

if password == '':
    print('password is empty')
elif password == 'python123':
    print('password is correct')
else:
    print('wrong password')